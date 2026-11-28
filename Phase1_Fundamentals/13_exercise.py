# Exercise 2: Print all even numbers between 1 and 50.
# Hint: Use a for loop and range().
print("all even numbers between 1 and 50")
for i in range(1,51):
    if i%2==0:
        print(i, end=" ")


# alternate solution
# for i in range(2, 51, 2):
#     print(i, end=" ")

# range(start, stop, step)