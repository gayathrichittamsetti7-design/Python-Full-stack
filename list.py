# list creation dynamically
T1 = eval(input("Enter tuple elements: "))  
print(type(T1))
print(T1)

#accessing elements and slicing
lst = [1, 2, 3, 4, 5, 6, 7]
# Indexing (0-based)
print(lst[0])   
print(lst[3])   
print(lst[-1])  
# Slicing
print(lst[0:6])   
print(lst[:])     
print(lst[2:5])
print(lst[1:6:2]) 
print(lst[-3:])    
print(lst[:-1])   
print(lst[-3:-1]) 

#Access a specific index when iterating
lst2 = [30, 40, 50, "Ram", 1, "Gopal", 80]
for i in range(len(lst2)):
    if i == 2:
        print(lst2[i])  
        