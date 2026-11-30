# Exercise 1 — List operations

# Given a list of numbers, create a new list containing only unique even numbers. 
# Sort the result in ascending order.
# Hint: Try combining set(), list comprehension and sort().

a = [1,8,2,3,4,5,3,2,4,6]
# a.sort()
print(a)

b = sorted({n for n in a if n%2==0})

print(b)