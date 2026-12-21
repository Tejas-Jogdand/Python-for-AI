from langgraph.graph import StateGraph, START, END
from state import MarketingState
from agents import researcher, writer, reviewer, supervisor 

builder = StateGraph(MarketingState)

builder.add_node("supervisor", supervisor)
builder.add_node("researcher", researcher)
builder.add_node("writer", writer)
builder.add_node("reviewer", reviewer)

builder.add_edge(START, "supervisor")

def route_supervisor(state: MarketingState):
    return state["next"]

builder.add_conditional_edges(
    "supervisor",
    route_supervisor,
    {
        "researcher": "researcher",
        "writer": "writer",
        "reviewer": "reviewer",
        "finish": END
    }
)

builder.add_edge("researcher", "supervisor")
builder.add_edge("writer", "supervisor")
builder.add_edge("reviewer", "supervisor")

app = builder.compile()