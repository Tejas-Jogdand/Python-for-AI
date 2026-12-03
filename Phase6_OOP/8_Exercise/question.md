# Mini AI Assistant

## Requirements

### Your class should have:
#### Attributes

- name
- model
- conversation_history (a list)

#### Methods
- `add_message(role, content)` — adds a message to history.
- `get_history()` — returns conversation history.
- `reset()` — clears conversation history.
- `get_info()` — returns the assistant's name and model.

#### Additional requirements
- Use type hints.
- Initialise instance attributes inside `__init__`.
- Don't use a shared class-level list for conversation history.
- Use dictionaries to represent messages.

## Expected usaage:

` 
assistant = AIAssistant("Tejas AI", "example-model")
assistant.add_message("user", "Explain Python OOP")
assistant.add_message(
    "assistant",
    "OOP organises code around objects."
)
print(assistant.get_history())
assistant.reset()
print(assistant.get_history()) 
`

## Expected output before reset:

`
[
    {
        "role": "user",
        "content": "Explain Python OOP"
    },
    {
        "role": "assistant",
        "content": "OOP organises code around objects."
    }
]
`

## After reset:

`[]`