# Add one more condition:
# - If the query contains refund, route it to a new refund_support node.
# - That node should return "Your refund request has been received."

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from typing import Literal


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
    
    elif "refund" in query:
        category = "refund_support"

    else:
        category = "general_support"

    print("Classification:", category)

    return {"category": category}

# 3. Define routing function

def route_query(
    state: SupportState
) -> Literal["account", "billing", "technical", "general"]:

    return state["category"]

# 4. Creating handler nodes

def account_support(state: SupportState):
    return {
        "response": "Use the Forgot Password option."
    }


def billing_support(state: SupportState):
    return {
        "response": "Please check your billing dashboard."
    }


def technical_support(state: SupportState):
    return {
        "response": "Please share the error message."
    }


def general_support(state: SupportState):
    return {
        "response": "Please provide more details."
    }

def refund_support(state: SupportState):
    return {
        "Your refund request has been received."
    }

# 5. Create graph builder
builder = StateGraph(SupportState)

# Register nodes
builder.add_node("classify", classify_query)
builder.add_node("account", account_support)
builder.add_node("billing", billing_support)
builder.add_node("technical", technical_support)
builder.add_node("refund", refund_support)
builder.add_node("general", general_support)

# Define starting point
builder.add_edge(START, "classify")

# Define conditional routing
builder.add_conditional_edges(
    "classify",
    route_query,
    {
        "account": "account",
        "billing": "billing",
        "technical": "technical",
        "refund": "refund",
        "general": "general"
    }
)

# All handlers finish the workflow
builder.add_edge("account", END)
builder.add_edge("billing", END)
builder.add_edge("technical", END)
builder.add_edge("refund", END)
builder.add_edge("general", END)

graph = builder.compile()

#Execute 
result = graph.invoke({
    "user_query": "My application is showing an error.",
    "category": "",
    "response": ""
})

print(result)