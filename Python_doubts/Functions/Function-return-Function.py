def calculate(a,b):
    return a+b

def create_calculator(a,b):
    return calculate(a,b)


print(type(create_calculator))
print(create_calculator(5,8))