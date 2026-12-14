from threading import Thread
from transformers import TextIteratorStreamer


def stream_response(generator, messages):

    model = generator.model
    tokenizer = generator.tokenizer

    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt",         #return input ids in pytorch tensors
        return_dict=True             #return tensors in python dictionly 
    ).to(model.device)               #Moves tensors to cpu/gpu where model is laoded. to avoid device missmatch of model n inputs(from tokenizer)

    streamer = TextIteratorStreamer(      #creating class object
        tokenizer,
        skip_prompt=True,
        skip_special_tokens=True
    )

    generation_kwargs = {
        **inputs,            #unpackss imput dictionry
        "streamer": streamer,
        "max_new_tokens": 300,
        "do_sample": False
    }

    def generate_with_cleanup():
        try:
            model.generate(**generation_kwargs)
        finally:
            streamer.end()

    thread = Thread(target=generate_with_cleanup)

    thread.start()

    generated_chunks = []

    for chunk in streamer:
        print(chunk, end="", flush=True)
        generated_chunks.append(chunk)

    thread.join()

    return "".join(generated_chunks)