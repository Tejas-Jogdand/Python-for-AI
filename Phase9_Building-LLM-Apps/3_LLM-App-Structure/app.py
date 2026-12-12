from model import load_model, generate_response
from conversation import (
    create_conversation,
    add_message,
    reset_conversation
)
 

def main():
    print("Loading model...")
    generator = load_model()

    messages = create_conversation()

    print("Assistant ready!")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input.lower() == "reset":
            reset_conversation(messages)
            print("Conversation reset.")
            continue

        add_message(messages, "user", user_input)

        reply = generate_response(generator, messages)

        add_message(messages, "assistant", reply)

        print(f"\nAssistant: {reply}")


if __name__ == "__main__":
    main()