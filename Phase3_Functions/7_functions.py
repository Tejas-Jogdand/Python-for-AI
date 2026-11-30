# In Python, functions are objects. That means you can:
# - Assign them to variables.
# - Pass them as arguments.
# - Return them from other functions.
# - Store them in lists or dictionaries.

def calculate():
    return "Calculation completed"

def search():
    return "Search completed"

tools = {
    "calculator": calculate,         #() calls the function hence skiped
    "search": search
}

result = tools["calculator"]()       #() calls the function hence used

print(result)