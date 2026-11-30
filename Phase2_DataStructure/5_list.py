# Method	Purpose	Example
# append()	Add one element at the end	a.append(60)
# extend()	Add multiple elements	a.extend([60, 70])
# insert()	Insert at a particular index	a.insert(1, 15)
# remove()	Remove first matching value	a.remove(20)
# pop()	Remove and return an element	a.pop()
# sort()	Sort the original list	a.sort()
# reverse()	Reverse original list	a.reverse()
# count()	Count occurrences	a.count(20)
# index()	Find first matching index	a.index(20)

numbers = [1,2,3,4]
print(numbers)

numbers.append(2)
print(numbers)

numbers.extend([2,6])
print(numbers)

print(numbers.pop())
print(numbers)

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

print(numbers.count(2))
print(numbers)

print(numbers.index(2))
print(numbers)