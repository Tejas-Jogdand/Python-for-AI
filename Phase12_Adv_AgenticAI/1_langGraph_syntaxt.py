from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


class SupportState(TypedDict):
    user_query: str
    category: str


def classify_query(state: SupportState):
    return {
        "category": "account_support"
    }


builder = StateGraph(SupportState)

builder.add_node("classify", classify_query)

builder.add_edge(START, "classify")
builder.add_edge("classify", END)

graph = builder.compile()

result = graph.invoke({
    "user_query": "How do I reset my password?",
    "category": ""
})

print(result)