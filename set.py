#Using eval() Function
T1 = eval(input("Enter set elements: "))   # Example: {10, 20, 30}
print(type(T1))
print(T1)

#accessing set elements
s = {10, 20, 30, 40, 50}
print(30 in s)
print(60 not in s)

#Iteration
s = {10, 20, 30, 40, 50}
for i in s:
    print(i)

#add() — Add Single Element
my_set = {1, 3}
my_set.add(2)
print(my_set)

#update() — Add Multiple Elements
my_set = {1, 3}
my_set.update([2, 3, 4])
print(my_set)
my_set.update([4, 5], {1, 6, 8}, (9, 10))
print(my_set)

#Deleting Elements
# remove() — Removes Element (Error if Not Found)
s = {10, 20, 30, 40, 50}
s.remove(30)
print(s)
#discard, pop, clear methods are also used to delete elements

#Copying Sets
#copy() — Creates a Shallow Copy
s1 = {10, 20, 30, 40, 50}
s2 = s1.copy()
print(s1, s2)
print(id(s1), id(s2))

#set operations
s1 = {10, 20, 30, 40}
s2 = {10, 50, 60}
print(s1.union(s2))              # {10, 20, 30, 40, 50, 60}
print(s1.intersection(s2))       # {10}
print(s1.difference(s2))         # {20, 30, 40}
print(s1.symmetric_difference(s2))  # {20, 30, 40, 50, 60}



