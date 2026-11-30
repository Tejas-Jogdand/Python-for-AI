#Traditional approach
numbers = [1, 2, 3, 4, 5]
squares = []

for n in numbers:
    squares.append(n * n)

print(squares)

#Pythonic approach
squares = [n * n for n in numbers]

print(squares)

# Adding condition 
even_numbers = [n for n in numbers if n % 2 == 0]

print(even_numbers)

# Dictionary comprehnsion
numbers = [1, 2, 3, 4, 5]

square_map = {n: n*n for n in numbers}

print(square_map)