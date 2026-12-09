# A function is called a Higher-Order Function if it does at least one of these:
# 1. Accepts another function as an argument.
# 2. Returns another function.

# example 1 
# def shout(text):
#     return text.upper()

# def whisper(text):
#     return text.lower()

# # Higher-order function accepting 'func' as an argument
# def greet(func):
#     message = func("Hello, Python!")
#     print(message)

# greet(shout)    # Output: HELLO, PYTHON!
# greet(whisper)  # Output: hello, python!


# example 2 

# numbers = [1, 2, 3, 4]

# result = map(lambda x: x * 2, numbers)

# print(result)
# print(list(result))

# example 3

students = ["Rahul", "Tejas", "Amit"]

result = sorted(students, key=len)   #sorted() accepts len as a function to determine sorting order.

print(result)