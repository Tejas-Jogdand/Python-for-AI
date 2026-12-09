from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)


messages = [
    {
        "role": "user",
        "content": "my name is tejas"
    },
    {
        "role": "user",
        "content": "what is my name?"
    }
]

response = generator(
    messages,
    max_new_tokens=150,
    do_sample=False
)

print(response[0]["generated_text"][-1]["content"])