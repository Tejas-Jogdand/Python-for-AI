from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define state
class SupportState(TypedDict):
    user_query: str
    category: str
    response: str


# 2. Define nodes
def classify_query(state: SupportState):

    query = state["user_query"].lower()

    if "password" in query or "login" in query:
        category = "account_support"

    elif "payment" in query or "invoice" in query:
        category = "billing_support"

    elif "error" in query or "bug" in query:
        category = "technical_support"
    
    else:
        category = "general_support"

    print("Classification:", category)

    return {"category": category}


def generate_response(state: SupportState):

    if state["category"] == "account_support":
        response = "Use the Forgot Password option."

    elif state["category"] == "billing_support":
        response = "Check your billing dashboard."
    
    elif state["category"] == "technical_support":
        response = "Please share the error message so we can investigate."

    else:
        response = "Please provide more details."

    print("Response generated:", response)

    return {"response": response}


# 3. Create graph builder
builder = StateGraph(SupportState)


# 4. Register nodes
builder.add_node("classify", classify_query)
builder.add_node("generate", generate_response)


# 5. Connect nodes
builder.add_edge(START, "classify")
builder.add_edge("classify", "generate")
builder.add_edge("generate", END)


# 6. Compile graph
graph = builder.compile()


# 7. Execute graph
result = graph.invoke({
    "user_query": "app is throwing error",
    "category": "",
    "response": ""
})


print("\nFinal result:", result)