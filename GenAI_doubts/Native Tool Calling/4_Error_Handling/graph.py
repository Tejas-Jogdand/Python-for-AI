from langchain_ollama import ChatOllama

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition
)

from tools import TOOLS


model = ChatOllama(
    model="qwen2.5:7b",
    temperature=0
)

model_with_tools = model.bind_tools(TOOLS)


def agent_node(state: MessagesState):

    response = model_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

builder = StateGraph(MessagesState)

# Register nodes
builder.add_node("agent", agent_node)
builder.add_node(
    "tools",
    ToolNode(
        TOOLS,
        handle_tool_errors=(
            "The calculation failed. "
            "Do not invent a result. "
            "Explain the error to the user."
        )
    )
)

# Starting point
builder.add_edge(START, "agent")

# Conditional routing
builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": END
    }
)

# After tool execution, return to the agent
builder.add_edge("tools", "agent")

# Compile
graph = builder.compile()