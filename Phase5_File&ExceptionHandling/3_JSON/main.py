import json
# Serialization — Python to JSON
person = {
    "Name":"Tejas",
    "Age":23
}
json_data = json.dumps(person)

print(json_data)
print(type(json_data))

# Deserialization — JSON to Python

json_data2 = '{"Name":"Tejas","Age":23}'
json_to_python = json.loads(json_data2)

print(json_to_python)
print(type(json_to_python))

# json.dump()	Write JSON to a file
# json.dumps()	Convert Python object to JSON string
# json.load()	Read JSON from a file
# json.loads()	Parse JSON string into Python object

# A simple way to remember:
# - s means string.
# - Without s, you work with a file object.