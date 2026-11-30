# A lambda is a small anonymous function.

students = [
    {"name": "Tejas", "age": 24},
    {"name": "Rahul", "age": 22},
    {"name": "Amit", "age": 26}
]

students.sort(key=lambda student: student["age"])

print(students)