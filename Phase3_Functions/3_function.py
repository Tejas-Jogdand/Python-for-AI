#Positional & keyword aurguments


def introduce(name, age, city):
    print(name, age, city)

introduce("Tejas", city="Pune", age=24)


#Default arguments

def generate_response(prompt, temperature=0.7):
    print(f"Prompt: {prompt}")
    print(f"Temperature: {temperature}")

generate_response("Explain Python")
generate_response("Explain Python", 0.2)