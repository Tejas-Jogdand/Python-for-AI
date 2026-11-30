# Iterating over a list

names = ["Tejas", "Rahul", "Vishal"]

for name in names:
    print(name)

# When you need both the index and the value:
for index, name in enumerate(names,1):
    print(index, name)