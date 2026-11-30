# Exercise 2 — JSON

# Create a Python dictionary representing an AI assistant with name, model and capabilities. 
# Save it to assistant.json. Read it back and print the model name.
# Hint: Use json.dump(), json.load() and indent=4.

import json

assistant = {
    "name":"ChatGpt",
    "model":"gpt4o",
    "capabilities": [
        "Programming",
        "Code explanation",
        "Problem solving"
    ]
}

with open("assistant.json","w") as file:
    json.dump(assistant,file,indent=4)

with open("assistant.json","r") as file:
    content = json.load(file)

    print(content["model"])