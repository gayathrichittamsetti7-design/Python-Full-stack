#basic usage of enumerate function
x = ('apple', 'banana', 'cherry')
y = enumerate(x)
print(list(y))

#using custom start index
fruits=['apple', 'banana', 'cherry']
for index, fruits in enumerate(fruits, start=100):
    print(index, fruits)

#practical use in loops
names=['rama', 'krishna', 'mohan']
for i, name in enumerate(names):
    print(f"Index {i} -> {name}")
