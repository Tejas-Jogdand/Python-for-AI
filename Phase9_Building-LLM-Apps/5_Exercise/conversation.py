from prompts import SYSTEM_PROMPT

def create_conversation():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

def add_message(message, role, content):
    message.append({
        "role": role,
        "content": content
    })

def reset_conversation(message):
    message.clear()

    message.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })
