# Flexible calculator
# Write a function called calculate_sum() that:
# 1. Accepts any number of positional arguments using *args.
# 2. Adds all the numbers.
# 3. Returns the total.
# 4. Prints the result outside the function.

# Expected usage
# print(calculate_sum(10, 20))
# print(calculate_sum(10, 20, 30, 40))

def calculate_sum(*args) -> int:
    total:int = 0
    for arg in args:
        total = total + arg
    return total

print(calculate_sum(10, 20))