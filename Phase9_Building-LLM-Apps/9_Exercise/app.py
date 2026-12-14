from schemas import validate_raw_json
from model import load_model, generate_response
from conversation import create_conversation, reset_conversation, add_message
from tools import TOOLS
import json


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

        assistant_reply =  generate_response(generator,message)
        print(assistant_reply)

        try:
            #testing because 0.5B model does not responds with json properly
            # assistant_reply = """
            # {
            #     "action": "tool_call",
            #     "tool_name": "add_numbers",
            #     "arguments": {
            #         "a": 10,
            #         "b": 236
            #         }
            # }
            # """

            response_data = validate_raw_json(assistant_reply)

            if response_data is None:
                continue

            if response_data.action == "final_answer":
                add_message(message,"assistant",response_data.content)
                print(f"\nAssistant: {response_data.content}")
                pass 

            else:
                tool_name = response_data.tool_name
                
                if tool_name not in TOOLS:
                    raise ValueError("Tool not fouund")

                arguments = response_data.arguments   #this retunrs class schema.NumbersArg 
                args_dict = arguments.model_dump()    # using model_dump() to get dic
                result = TOOLS[tool_name](**args_dict)

                add_message(message,"tool",f"The result is {result}")

                final_response = generate_response(generator, message)

                final_decision = validate_raw_json(final_response)

                if final_decision is None:
                    print("Could not generate final answer.")
                    continue

                if final_decision.action == "final_answer":
                    add_message(message, "assistant", final_response)
                    print(f"\nAssistant: {final_decision.content}")
                else:
                    print("Unexpected additional tool request.")


        except json.JSONDecodeError:
            print("Invalid JSON response")


if (__name__ == "__main__"):
    main()