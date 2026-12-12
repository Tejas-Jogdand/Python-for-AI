from email import message
from model import load_model
from conversation import create_conversation, reset_conversation, add_message
from streamer import stream_response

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

        print("\nAssistant: ", end="", flush=True)
        assistant_reply = stream_response(generator,message)

        add_message(message,"assistant",assistant_reply)
        print()




if __name__ == "__main__" :
    main()