# Project: Number Analyzer

# The program should:
# 1. Take a number from the user.
# 2. Check whether it's positive, negative or zero.
# 3. Check whether it's even or odd.
# 4. Print its multiplication table.

num = int(input("Enter a number:"))

if num > 0 :
    print(f"{num} is positive number.")
elif num < 0 :
    print(f"{num} is negative number.")
else :
    print("Number is zero")

if num%2==0 :
    print(f"{num} is even number.")
else :
    print(f"{num} is odd number.")

print(f"\nMultiplication table of {num}:")

for i in range (1,11):
    print(f"{i}*{num} = {i*num}")