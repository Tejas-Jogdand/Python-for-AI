def greet(name):
    return f'Hello {name}'

def execute(func, val):
    return func(val)

print(execute(greet,"Tejas"))