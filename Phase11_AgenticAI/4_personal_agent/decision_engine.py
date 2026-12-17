from schemas import decision_adapter
from prompts import SYSTEM_PROMPT
from model import generate_response


def get_llm_decision(state, memory, generator):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(memory.get_history())

    # Convert tool messages into user-readable
    # feedback for this simplified chat protocol.
    
    # This is an adaptation for our current model and message format. 
    # It isn't a universal Agentic AI rule. 
    # Models and APIs that support native tool calling can handle tool messages using their own structured format.
    for index, message in enumerate(messages):
        if index > 0 and message["role"] == "tool":
            messages[index] = {
                "role": "user",
                "content": f"Tool result: {message['content']}"
            }

    raw_response = generate_response(
        generator,
        messages
    )

    return decision_adapter.validate_json(raw_response)