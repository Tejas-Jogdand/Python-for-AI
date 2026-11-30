# Exercise 2 — Dictionary operations

# Create a student dictionary with name, age and a list of subjects. 
# Add a new subject, update the age and print all key-value pairs.
# Hint: Use update(), append() and items().

student = {
    "name" : "Tejas",
    "age" : 23,
    "subjects" : ["History", "Maths", "Science"]
}

student["subjects"].append("English")

student.update({
    "age":24
})

# print(student.items()) #prints dic view object
for key, value in student.items():
    print(key, value)