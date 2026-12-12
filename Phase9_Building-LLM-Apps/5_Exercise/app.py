from transformers.models.pi05.modeling_pi05 import PI05RotaryEmbedding
from email import message
from model import load_model, generate_response
from schema import schema_validator
from conversation import create_conversation, reset_conversation, add_message

def main():
    print("loading model...")
    
    generator = load_model()
    
    print("model loaded.")
    message = create_conversation()

    while True :
        
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == "exit":
            print("Good bye")
            break

        if not user_input :
            continue

        if user_input.lower() == "reset":
            reset_conversation(message)
            print("Reseted")
            continue
            
        add_message(message,"user",user_input)
        reply = generate_response(generator,message)

        validated_task = schema_validator(reply)
        if validated_task is None:
            continue

        add_message(message,"assistant",reply)

        print(f"\nAssistant:\n{validated_task.model_dump_json(indent=2)}")






if __name__ == "__main__" :
    main()