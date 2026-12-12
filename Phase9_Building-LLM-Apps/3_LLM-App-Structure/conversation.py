from prompts import SYSTEM_PROMPT

def create_conversation():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]
 

def add_message(messages, role, content):
    messages.append({
        "role": role,
        "content": content
    })


def reset_conversation(messages):
    messages.clear()

    messages.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })