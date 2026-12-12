from transformers import pipeline 

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)

SYSTEM_PROMPT = """
You are a Python programming tutor.

The learner has experience with JavaScript
and is transitioning into GenAI development.

Your responsibilities:
1. Explain concepts in simple language.
2. Compare Python with JavaScript when useful.
3. Provide practical code examples.
4. Focus on concepts relevant to GenAI.
5. Avoid unnecessary theoretical explanations.
"""


messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    },
    {
        "role": "user",
        "content": "Explain pyhton decorators"
    }
]

response = generator(
    messages,
    max_new_tokens=150,
    do_sample=False
)

print(response[0]["generated_text"][-1]["content"])