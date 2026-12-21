from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    ToolMessage
)


def mock_agent(state):

    last_message = state["messages"][-1]

    # Initial decision
    if isinstance(last_message, HumanMessage):

        return {
            "messages": [
                AIMessage(
                    content="Calculating subtotal.",
                    tool_calls=[
                        {
                            "name": "multiply_numbers",
                            "args": {
                                "a": 100,
                                "b": 5
                            },
                            "id": "call_1"
                        }
                    ]
                )
            ]
        }

    # React to previous tool execution
    if isinstance(last_message, ToolMessage):

        if last_message.name == "multiply_numbers":

            subtotal = float(last_message.content)

            return {
                "messages": [
                    AIMessage(
                        content="Adding delivery charges.",
                        tool_calls=[
                            {
                                "name": "add_numbers",
                                "args": {
                                    "a": subtotal,
                                    "b": 50
                                },
                                "id": "call_2"
                            }
                        ]
                    )
                ]
            }

        elif last_message.name == "add_numbers":

            total = float(last_message.content)

            return {
                "messages": [
                    AIMessage(
                        content="Preparing expense submission.",
                        tool_calls=[
                            {
                                "name": "submit_expense",
                                "args": {
                                    "amount": total,
                                    "description": "Product purchase"
                                },
                                "id": "call_3"
                            }
                        ]
                    )
                ]
            }

        elif last_message.name == "submit_expense":

            return {
                "messages": [
                    AIMessage(
                        content=str(last_message.content)
                    )
                ]
            }