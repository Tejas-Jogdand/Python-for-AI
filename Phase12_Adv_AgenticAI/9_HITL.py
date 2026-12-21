from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# 1. Define graph state
class RefundState(TypedDict):
    customer_id: str
    amount: float
    approved: bool
    reason: str
    result: str


# 2. Create approval node
def request_approval(state: RefundState):

    approval = interrupt({
        "message": "Please review this refund request.",
        "customer_id": state["customer_id"],
        "amount": state["amount"]
    })

    return {
        "approved": approval
    }


# 3. Create refund execution node
def process_refund(state: RefundState):

    if state["approved"]:
        result = (
            f"Refund of {state['amount']} "
            f"approved for {state['customer_id']}."
        )
    else:
        result = "Refund rejected. No action performed."

    return {
        "result": result
    }


# 4. Build graph
builder = StateGraph(RefundState)

builder.add_node("approval", request_approval)
builder.add_node("process_refund", process_refund)

builder.add_edge(START, "approval")
builder.add_edge("approval", "process_refund")
builder.add_edge("process_refund", END)


# 5. Add checkpointing
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)


# 6. Start execution
config = {
    "configurable": {
        "thread_id": "refund_001"
    }
}

initial_result = graph.invoke(
    {
        "customer_id": "customer_123",
        "amount": 5000,
        "approved": False,
        "result": ""
    },
    config=config
)
# print(initial_result)

# 7. Display interruption to human
interrupt_data = initial_result["__interrupt__"][0].value

print("\nApproval required:")
print(interrupt_data)


# 8. Get human decision
human_input = input(
    "\nApprove refund? (yes/no): "
).strip().lower()

approved = human_input == "yes"
# print(approved)


# 9. Resume graph
final_result = graph.invoke(
    Command(resume=approved),
    config=config
)

print("\nFinal result:")
print(final_result["result"])