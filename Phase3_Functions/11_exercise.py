# Exercise 3 — Build a mini tool registry


# Create two functions:
# def calculator(a, b):
#     return a + b

# def greet(name):
#     return f"Hello {name}!"

# Now:
# 1. Store both functions in a dictionary called tools.
# 2. Take a tool name and arguments.
# 3. Execute the corresponding function using the dictionary.
# 4. Print the result.

# Expected behaviour:
# tools["calculator"](10, 20)
# # 30

# tools["greet"]("Tejas")
# # Hello Tejas!

def calculator(a, b):
    return a + b

def greet(name):
    return f"Hello {name}!"

tools = {
    "calculator":calculator,
    "greet":greet
}

print(tools["calculator"](10, 20))
print(tools["greet"]("Tejas"))
