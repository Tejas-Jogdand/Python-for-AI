# A set is a collection of unique elements.
numbers = {10, 20, 30, 20, 10}

print(numbers)
# Duplicate values are automatically removed.

# Important: Sets don't guarantee positional indexing. You cannot do numbers[0].

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))


a.add(5)
a.remove(2) 
a.discard(10) 
print(a)
#remove() raises an error if an element doesn't exist.discard() doesn't.

#AI application: Sets can be useful for removing duplicate document IDs,
# unique tags, or tracking already-processed items.