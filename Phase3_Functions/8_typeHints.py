def add(a: int, b: int) -> int:
    return a + b

# a function handling AI messages:
def process_message(message: dict) -> str:
    return message.get("content", "")