#creation of tuple
T1 = ()                   
T2 = (20,)                
T3 = ("John", 102, 'USA', 10, "20")
T4 = (1, 2, 3, 4, 5, 6)
T5 = tuple((1, "Ram"))   
print(type(T2))
print(type(T3))
print(type(T4))
print(type(T5))

#Tuple Creation Dynamically (using eval())
T6 = eval(input("Enter tuple elements: "))  # Example: (10, 20, 30)
print(type(T6))
print(T6)

#Using range() Function
T7 = tuple(range(0, 11))
print(type(T7))
print(T7)

#Accessing Tuple Elements
my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
print(my_tuple[0])   # 'p'
print(my_tuple[5])   # 't'
#Accessing Nested Tuples
n_tuple = ("mouse", [8, 4, 6], (1, 2, 3))
print(n_tuple[0][3])   # 's'
print(n_tuple[1][1])   # 4
#Accessing with Negative Index
my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
print(my_tuple[-1])   # 't'
print(my_tuple[-6])   # 'p'
#Access using Slicing
print(my_tuple[:])        # Entire tuple
print(my_tuple[1:4])      # ('e', 'r', 'm')
print(my_tuple[::2])      # Skipping elements

#Modifying Tuples

my_tuple = (4, 2, 3, [6, 5])
my_tuple[3][0] = 9  
print(my_tuple)     

#tuple operations
print((1, 2, 3) + (4, 5, 6))   
print(("Repeat",) * 3)

#Traversing Tuples
# Using for loop
t = (10, 20, 30, 40, 50)
for i in t:
    print(i)
#Using while loop
t = (10, 20, 30, 40, 50)
i = 0
while i < len(t):
    print(t[i])
    i += 1

    