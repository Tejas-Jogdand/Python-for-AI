user = {
    "name": "Tejas",
    "age": 23
}

# Add
user["city"] = "Pune"

# Update
user["age"] = 24

# Delete
del user["city"]

print(user)

#Update  multiple
user.update({
    "age": 24,
    "role": "AI Developer"
})

print(user)