# Exercise 1 — File handling

# Create a file called notes.txt. Write three lines into it.
# Then read the file and print each line.
# Hint: Use with open() and the appropriate file modes.
try:
    with open("notes.txt","w") as file:
        lines = "Hey \nMy name is Tejas. \nHow are you?"
        file.write(lines)
except OSError as e:
    print(e)

try:
    with open("notes.txt","r") as file:
        content = file.read()
        print(content)
except FileNotFoundError as e:
    print(f"File not found : {e}")