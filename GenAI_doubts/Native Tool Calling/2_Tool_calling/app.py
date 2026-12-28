from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from graph import graph


result = graph.invoke({
    "messages": [
        HumanMessage(
            content="First multiply 250 by 4. "
                    "Then add 150 to the result using the add tool. "
                    "Give me the final answer."
        )
    ]
   
})


# Inspect the complete execution history
for message in result["messages"]:

    print("\nMessage type:", type(message).__name__)
    print("Content:", message.content)

    if isinstance(message, AIMessage):
        if message.tool_calls:
            print("Tool calls:", message.tool_calls)

    if isinstance(message, ToolMessage):
        print("Executed tool:", message.name)
        print("Tool call ID:", message.tool_call_id)