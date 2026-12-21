from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from langchain_core.messages import AIMessage

from state import AgentState
from tools import TOOLS
from agent import mock_agent


# 1. Route based on the agent's decision
def route_after_agent(state: AgentState):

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


# 2. Request human approval
def approval_node(state: AgentState):

    last_message = state["messages"][-1]

    expense_call = next(
        call for call in last_message.tool_calls
        if call["name"] == "submit_expense"
    )

    decision = interrupt({
        "message": "Approve this expense submission?",
        "arguments": expense_call["args"]
    })

    if not isinstance(decision, bool):
        raise ValueError("Approval must be True or False")

    return {
        "approved": decision
    }


# 3. Route based on human decision
def route_after_approval(state: AgentState):

    if state["approved"]:
        return "tools"

    return "rejected"


# 4. Handle rejection
def reject_expense(state: AgentState):

    from langchain_core.messages import AIMessage

    return {
        "messages": [
            AIMessage(
                content="Expense submission was rejected. No expense was submitted."
            )
        ]
    }


# 5. Build graph
builder = StateGraph(AgentState)

builder.add_node("agent", mock_agent)
builder.add_node("tools", ToolNode(TOOLS))
builder.add_node("approval", approval_node)
builder.add_node("rejected", reject_expense)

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

builder.add_edge("tools", "agent")

builder.add_conditional_edges(
    "approval",
    route_after_approval,
    {
        "tools": "tools",
        "rejected": "rejected"
    }
)

builder.add_edge("rejected", END)


# 6. Add checkpointing
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)