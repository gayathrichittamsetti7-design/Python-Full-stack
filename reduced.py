#sum of all elements
from functools import reduce
seq=[10, 20, 30, 40]
def function(a, b):
    return a+b
result=reduce(function, seq)
print(result)

#maximum elements
from functools import reduce
result=reduce(lambda a, b: a if a > b else b,[2, 8, 4, 5])
print(result)
