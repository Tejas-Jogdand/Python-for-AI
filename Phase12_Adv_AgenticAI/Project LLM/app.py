from uuid import uuid4

from langchain_core.messages import HumanMessage
from langgraph.types import Command

from graph import graph


thread_id = str(uuid4())

config = {
    "configurable": {
        "thread_id": thread_id
    }
}


result = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content=(
                    "I purchased 5 items at ₹100 each "
                    "and paid ₹50 delivery charges. "
                    "Calculate the total and submit my expense."
                )
            )
        ],
        "approved": False
    },
    config=config
)


# Handle human approval interrupts
while result.get("__interrupt__"):

    approval_event = result["__interrupt__"][0]
    details = approval_event.value

    print("\n========== APPROVAL REQUIRED ==========")

    print("Description:", details["description"])
    print("Amount: ₹", details["amount"])

    answer = input(
        "\nApprove this expense? (yes/no): "
    ).strip().lower()

    approved = answer in {"yes", "y"}

    # Resume the same graph execution
    result = graph.invoke(
        Command(resume=approved),
        config=config
    )


# Display final response
print("\n========== FINAL RESPONSE ==========")

print(result["messages"][-1].content)