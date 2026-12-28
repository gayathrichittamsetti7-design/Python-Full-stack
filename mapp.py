#doubling numbers
ages=[10, 20, 30, 40, 50]
def function(n):
    return n + n 
result = map(function, ages)
print(list(result))

#merging two lists
a=[10, 20, 30, 40, 50]
b=[1, 2, 3, 4, 5, 6]  
print(list(map(lambda i, j: i + j, a, b)))

