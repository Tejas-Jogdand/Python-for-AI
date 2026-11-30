import json

messages = [
    {
        "role": "user",
        "content": "What is GenAI?"
    },
    {
        "role": "assistant",
        "content": "GenAI refers to Generative AI."
    }
]


def save_conversation(messages):

    try:
        with open("conversation.json", "w") as file:
            json.dump(messages, file, indent=4)

        print("Conversation saved successfully.")

    except OSError as error:
        print(f"File error: {error}")


def load_conversation():

    try:
        with open("conversation.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Conversation file not found.")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return []


save_conversation(messages)

conversation = load_conversation()

print(conversation)