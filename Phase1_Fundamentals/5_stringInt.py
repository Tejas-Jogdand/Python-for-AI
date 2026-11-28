age = 25

# This raises a TypeError
# print("Age: " + age)

# Correct approaches
print("Age: " + str(age))

print(type(age))
print(type(str(age)))

print(f"Age: {age}")