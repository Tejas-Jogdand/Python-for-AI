# `*args` — variable number of positional arguments

def add_numbers(*args):
    print(args)

add_numbers(10, 10)
add_numbers(10, 20, 30)
add_numbers(10, 20, 30, 40)

# When is *args useful in AI?
# When creating flexible functions that accept a variable number of inputs,
# such as combining text chunks or passing multiple values to a utility.
# The * collects all additional positional arguments into a tuple.


# **kwargs — variable number of keyword arguments

def configure_agent(**kwargs):
    print(kwargs)

configure_agent(
    model="gpt-4.1",
    temperature=0.7,
    max_tokens=1000
)

# combined example

def my_function(name, *args, **kwargs):
    print("Name:", name)
    print("Args:", args)
    print("Kwargs:", kwargs)

my_function(
    "Tejas",
    10,
    20,
    30,
    role="developer",
    learning="GenAI"
)


# You can also use * and ** when calling a function

def introduce(name, age, city):
    print(name, age, city)

person1 = ["Tejas", 24, "Pune"]

introduce(*person1)

person2 = {
    "name": "Tejas",
    "age": 24,
    "city": "Pune"
}

introduce(**person2)
