from langchain_core.messages import HumanMessage, ToolMessage
from graph import graph

result = graph.invoke(
    {
        "messages": [
            HumanMessage(
                content=(
                    "Divide 10 by 0 using the divide tool. "
                    "Explain what happens."
                )
            )
        ]
    },
    config={"recursion_limit": 6}
)

for message in result["messages"]:

    print("\nType:", type(message).__name__)
    print("Content:", message.content)

    if isinstance(message, ToolMessage):
        print("Tool:", message.name)
        print("Tool call ID:", message.tool_call_id)
        print("Status:", message.status)