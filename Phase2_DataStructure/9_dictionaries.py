# Important dictionary methods
# Method	Purpose
# keys()	Returns all keys
# values()	Returns all values
# items()	Returns key-value pairs
# get()	Safely retrieves a value
# update()	Updates dictionary
# pop()	Removes key and returns value
# clear()	Removes all entries

user = {
    "name": "Tejas",
    "age": 25,
    "role": "Developer"
}

print(user.keys())
print(user.values())
print(user.items())
print(user.pop("age"))
print(user)

# Iterating dictionarie
for key, value in user.items():
    print(f"{key}: {value}")