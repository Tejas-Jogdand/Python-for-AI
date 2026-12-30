from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    AIMessage,
    ToolMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from .tools import TOOLS


SYSTEM_PROMPT = """
You are an AI expense management assistant.

Your responsibilities:
1. Understand the user's expense request.
2. Use multiply and add for calculations.
3. Wait for calculation results before using dependent results.
4. Use submit_expense only after calculations are complete.
5. Never invent calculation results.
6. Never claim submission succeeded without a successful tool result.
7. Never retry a rejected submission automatically.
"""


# Extend shared message state
class ExpenseState(MessagesState):
    approved: bool


# Connect Qwen
model = ChatOllama(
    model="qwen2.5:7b",
    temperature=0
)

model_with_tools = model.bind_tools(TOOLS)


# 1. Agent node
async def agent_node(state: ExpenseState):

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        *state["messages"]
    ]

    response = await model_with_tools.ainvoke(messages)

    return {"messages": [response]}

# 2. Decide whether tools or approval are needed
def route_after_agent(state: ExpenseState):

    last_message = state["messages"][-1]

    if not isinstance(last_message, AIMessage):
        return END

    if not last_message.tool_calls:
        return END

    tool_names = [
        call["name"]
        for call in last_message.tool_calls
    ]

    if "submit_expense" in tool_names:
        return "approval"

    return "tools"


# 3. Human approval node
def approval_node(state: ExpenseState):

    last_message = state["messages"][-1]

    submission_call = next(
        call for call in last_message.tool_calls
        if call["name"] == "submit_expense"
    )

    args = submission_call["args"]

    decision = interrupt({
        "message": "Approval required for expense submission",
        "amount": args["amount"],
        "description": args["description"]
    })

    return {
        "approved": decision is True
    }


# 4. Route approval decision
def route_after_approval(state: ExpenseState):

    if state["approved"]:
        return "tools"

    return "rejected"


# 5. Handle rejection
def rejection_node(state: ExpenseState):

    last_message = state["messages"][-1]

    responses = []

    # Acknowledge every pending tool call without executing it.
    for call in last_message.tool_calls:

        responses.append(
            ToolMessage(
                name=call["name"],
                tool_call_id=call["id"],
                content=(
                    "Expense submission rejected by human approval. "
                    "No requested tools were executed."
                )
            )
        )

    return {
        "messages": responses
    }


# 6. Build graph
builder = StateGraph(ExpenseState)

builder.add_node("agent", agent_node)

builder.add_node(
    "tools",
    ToolNode(
        TOOLS,
        handle_tool_errors=True
    )
)

builder.add_node("approval", approval_node)
builder.add_node("rejected", rejection_node)

builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    route_after_agent,
    {
        "tools": "tools",
        "approval": "approval",
        END: END
    }
)

builder.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "tools": "tools",
        "rejected": "rejected"
    }
)

builder.add_edge("tools", "agent")
builder.add_edge("rejected", "agent")


# Checkpointing
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)