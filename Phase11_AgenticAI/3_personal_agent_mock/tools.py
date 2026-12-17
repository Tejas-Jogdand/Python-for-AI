def add_numbers(a: float, b: float):
    return a + b


def multiply_numbers(a: float, b: float):
    return a * b


def subtract_numbers(a: float, b: float):
    return a - b


TOOLS = {
    "add_numbers": add_numbers,
    "multiply_numbers": multiply_numbers,
    "subtract_numbers": subtract_numbers
}