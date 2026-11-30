from encodings import undefined
user = {
    "name": "Tejas",
    "age": 25,
    "role": "Developer"
}

#Accessing key values
print(user["name"])
print(user.get("name"))

# Accessing undefined key
# print(user["city"])               # Error
print(user.get("city"))             # returns none
print(user.get("city","unknown"))   # returns none, helps in handleing missing key safely