from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END



# 1. Define state
class SupportState(TypedDict):
    user_query: str
    tool_call: str
    result: str
    final_answer: str
    
def agent_node(state: SupportState):
    #LLM calls
    pass

def tool_node(state: SupportState):
    #Tools calls
    pass

def route_after_agent(state: SupportState):
    #based on agent decison it will choose tool node
    pass

builder = StateGraph(SupportState)

builder.add_node("agent", agent_node)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    route_after_agent,
    {
        "tools": "tools",
        "end": END
    }
)

builder.add_edge("tools", "agent")