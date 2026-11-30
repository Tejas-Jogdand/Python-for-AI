# Exercise 3 — Exception handling

# Create a calculator function that accepts two numbers and divides them.
# Handle invalid inputs and division by zero. 
# Also create a custom exception for a negative input.
# Hint: Use try/except, raise and a custom exception class.

class NegativeInteger(Exception) :
    pass

try:
    def calculator(a,b):
        if a < 0 or b < 0 :
            raise NegativeInteger("Negative numbers are not allowed")
        return a/b

except NegativeInteger as e :
    print(e)

    

try:
    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))

    result = calculator(a,b)

except ZeroDivisionError :
    print("Can not perform division with zero")

except ValueError :
    print("Please enter numbers only")

except NegativeInteger as e :
    print(e)

else :
    print(result)

finally :
    print("Execution completed")