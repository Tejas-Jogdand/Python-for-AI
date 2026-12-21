from langchain_core.messages import HumanMessage
from langgraph.types import Command

from graph import graph


def main():

    task = (
        "Calculate 100 multiplied by 5, "
        "add 50, and submit the expense."
    )

    config = {
        "configurable": {
            "thread_id": "expense_001"
        }
    }

    # print(graph.get_graph().draw_mermaid())

    # Start graph
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=task)
            ],
            "approved": None
        },
        config=config
    )

    # Handle interruption
    if result.get("__interrupt__"):

        approval_data = result["__interrupt__"][0].value

        print("\nApproval required:")
        print(approval_data)

        human_response = input(
            "\nApprove? (yes/no): "
        ).strip().lower()

        approved = human_response == "yes"

        # Resume graph
        result = graph.invoke(
            Command(resume=approved),
            config=config
        )

    print("\nFinal result:")

    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()