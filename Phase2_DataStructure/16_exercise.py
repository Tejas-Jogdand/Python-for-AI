# Exercise 3 — AI conversation data

# Create a list containing three dictionaries representing system, user and 
# assistant messages. Print only the messages written by the user and assistant.
# Hint: Use a for loop or list comprehension. Access role and content using dictionary keys.

messages = [
    {
        "role":"system",
        "content":"You are helpful AI assistant"
    },
    {
        "role":"user",
        "content":"Explain tuples in python"
    },
    {
        "role":"assistant",
        "content":"Tuples is datastructure in pyhton, once initialized can not be changed."
    }
]

result = [
    message["content"] 
    for message in messages 
    if message.get("role") in ("user","assistant")
]

print(result)