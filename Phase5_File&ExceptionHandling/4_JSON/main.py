import json

messages = [
    {
        "role": "user",
        "content": "Explain Python"
    },
    {
        "role": "assistant",
        "content": "Python is a programming language."
    }
]

# Save data
with open("conversation.json", "w") as file:
    json.dump(messages, file, indent=4)

# Reads data
with open("conversation.json", "r") as file:
    conversation = json.load(file)

print(conversation)