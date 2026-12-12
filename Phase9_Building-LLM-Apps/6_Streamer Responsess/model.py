from transformers import pipeline

def load_model():
    return pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct"
    )

# def generate_response(generator, message):
#     response = generator(
#         message,
#         max_new_tokens = 150,
#         do_sample = False
#     )

#     return response[0]["generated_text"][-1]["content"]