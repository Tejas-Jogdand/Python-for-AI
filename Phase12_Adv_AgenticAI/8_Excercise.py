import operator

from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver


class ChatState(TypedDict):
    messages: Annotated[list[str], operator.add]   #reducer : append new str to list
    reply: str


def chat_node(state: ChatState):

    history = state["messages"]

    user_messages = [
        msg for msg in history
        if msg.startswith("User:")
    ]

    name = None

    for msg in user_messages:
        if msg.startswith("User: My name is "):
            name = msg.removeprefix(
                "User: My name is "
            ).rstrip(".")

    current_question = user_messages[-1].lower()

    if "what is my name" in current_question:
        if name:
            reply = f"Your name is {name}."
        else:
            reply = "I don't know your name yet."
    else:
        reply = "Hello! I've received your message."

    # print(history)

    return {
        "messages": [f"Assistant: {reply}"],
        "reply": reply
    }


builder = StateGraph(ChatState)

builder.add_node("chat", chat_node)

builder.add_edge(START, "chat")
builder.add_edge("chat", END)

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)

config = {
    "configurable": {
        "thread_id": "conversation_001"
    }
}

config2 = {
    "configurable": {
        "thread_id": "conversation_002"
    }
}

snapshot = graph.get_state(config)

print(snapshot.values)
print(snapshot.next)


# First interaction
result = graph.invoke(
    {
        "messages": ["User: My name is Tejas."]
    },
    config
)


print(result["reply"])


# Second interaction
result = graph.invoke(
    {
        "messages": ["User: What is my name?"]
    },
    config
)

print(result["reply"])

snapshot = graph.get_state(config)

print(snapshot.values)
print(snapshot.next)


result = graph.invoke(
    {
        "messages": ["User: What is my name?"]
    },
    config2
)

print(result["reply"])
