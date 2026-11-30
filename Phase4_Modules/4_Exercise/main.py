# Exercise 1 — Modules

# Create calculator.py with add(), subtract() and multiply() functions. 
# Import these functions into main.py and execute them.
# Hint: Try both import calculator and from calculator import add.

import calculator
from calculator import add

print(add(3,3,2,4))
print(calculator.multiply(3,2))
print(calculator.subtract(2,3))