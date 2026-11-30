# Create a function called configure_assistant() that:
# 1. Accepts a required name parameter.
# 2. Accepts any number of keyword arguments using **kwargs.
# 3. Prints the assistant's name.
# 4. Prints all the configuration values.

# Expected usage
# configure_assistant(
#     "MyAssistant",
#     model="gpt-4.1",
#     temperature=0.7,
#     max_tokens=1000
# )

def configure_assistant(name:str,**kwargs) -> None:
    print(f"Assistant:{name}")
    for key, value in kwargs.items():
        print(f"{key}:{value}")

configure_assistant(
    "MyAssistant",
    model="gpt-4.1",
    temperature=0.7,
    max_tokens=1000
)