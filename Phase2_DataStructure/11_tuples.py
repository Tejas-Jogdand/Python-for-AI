# Tuples
# A tuple is an ordered collection that cannot be modified after creation.

coordinates = (18.5204, 73.8567)

print(coordinates[0])
print(coordinates[1])

# coordinates[0]=12.231 #TypeError

# Where are tuples useful?

# For values that should remain grouped and not be modified, such as coordinates,
# fixed configuration values or returning multiple values from a function.

# Remember that tuple immutability applies to the tuple's elements themselves;
# a mutable object stored inside a tuple can still be modified.
