from transformers import pipeline


def load_generator():
    return pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct"
    )


def generate_answer(generator, query, context):

    messages = [
        {
            "role": "system",
            "content": """
            You are a helpful AI assistant.
            Answer questions using only the provided context.
            If the answer is not available in the context,
            say that you don't have enough information.
            Do not invent facts.
            """
        },
        {
            "role": "user",
            "content": f"""
            Context:
            {context}

            Question:
            {query}
            """
        }
    ]

    response = generator(
        messages,
        max_new_tokens=200,
        do_sample=False
    )

    return response[0]["generated_text"][-1]["content"]