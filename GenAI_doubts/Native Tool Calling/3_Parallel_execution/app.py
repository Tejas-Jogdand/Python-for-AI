from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from graph import graph


result = graph.invoke({
    "messages": [
        HumanMessage(
            content=(
                "Calculate 250 multiplied by 4, "
                "and 18 multiplied by 7. "
                "These calculations are independent. "
                "Use the multiply tool for both. "
                "Request both calculations together if possible, "
                "then report both results."
            )
        )
    ]
})


for message in result["messages"]:

    if isinstance(message, AIMessage):

        if message.tool_calls:
            print("\nAI requested tools:")

            for call in message.tool_calls:
                print(
                    call["name"],
                    call["args"],
                    call["id"]
                )

        else:
            print("\nFinal answer:", message.content)

    elif isinstance(message, ToolMessage):

        print(
            "\nTool result:",
            message.name,
            message.content,
            message.tool_call_id
        )