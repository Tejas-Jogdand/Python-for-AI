# from tools import multiply, add

# print("Tool name:", multiply.name)

# print("\nTool description:")
# print(multiply.description)

# print("\nTool arguments:")
# print(multiply.args)

# print("\nTool schema:")
# print(multiply.args_schema.model_json_schema())


# result = multiply.invoke({
#     "a": 250,
#     "b": 4
# })

# print("\nResult:", result)

from langchain_ollama import ChatOllama

from tools import TOOLS


# Connect to the local Ollama model
model = ChatOllama(
    model="qwen2.5:7b",  # Replace with your installed model
    temperature=0
)


# Make tools available to the model
model_with_tools = model.bind_tools(TOOLS)


# Ask the model to use a tool
response = model_with_tools.invoke(
    "Calculate 250 multiplied by 4. "
    "Use the multiply tool."
)


# Inspect the response
print("Response type:", type(response))

print("Response :", response)

print("\nContent:")
print(response.content)

print("\nTool calls:")
print(response.tool_calls)