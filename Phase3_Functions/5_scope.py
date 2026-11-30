# LEGB rule : local - Enclosing - Global - Built-in

count = 0

def increment():
    global count
    count += 1

increment()

print(count)  # 1