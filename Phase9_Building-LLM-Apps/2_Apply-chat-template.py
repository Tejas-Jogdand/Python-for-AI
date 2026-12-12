from transformers import pipeline 

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)

messages = [
    {
        "role": "system",
        "content": "You are python tutor"
    },
    {
        "role": "user",
        "content": "Explain pyhton decorators"
    }
]


formatted_prompt = generator.tokenizer.apply_chat_template(
    messages,
    tokenize=True,
    add_generation_prompt=False
)

print(formatted_prompt)