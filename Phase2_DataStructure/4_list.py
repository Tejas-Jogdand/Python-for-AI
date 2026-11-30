numbers = [10, 20, 30]

numbers.append(40)
print(numbers)
# print(type(numbers))
# print(type(numbers[0]))
# print(numbers[3])
# print(type(numbers[3]))

numbers.extend([50, 60])
print(numbers)
# print(numbers[4])
# print(type(numbers[4]))

a = [1, 2]
a.append([3, 4])

print(a)
# [1, 2, [3, 4]]
print(a[2])
print(type(a[2]))