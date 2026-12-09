
from transformers import pipeline

print("Loading Qwen model...")

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)

print("Model loaded successfully!")
print(generator)
print(type(generator))

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI programming assistant. "
                   "Explain concepts in simple language."
    }
]

while True:
    user_input = str(input("\nYou: ").strip())

    if not user_input:
        continue

    if user_input.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    if user_input.lower() == "reset":
        messages = messages[:1]
        print("Assistant: Conversation history cleared.")
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = generator(
        messages,                  #sends context
        max_new_tokens=150,
        do_sample=False
    )

    print(response)
    assistant_reply = response[0]["generated_text"][-1]["content"]


    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    print(f"\nAssistant: {assistant_reply}")

  