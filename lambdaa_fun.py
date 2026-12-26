#simple addition 
x=lambda a, b, c:a+b+c 
print(x(1, 5, 4))

#one line lambda
print((lambda a, b: a+b)(10, 20))

#square of a number
x=lambda n:n * n 
print(x(5))
print((lambda n: n *n)(10))

#return maximum
y=lambda a, b: a if a> b else b
print(y(10, 20))
print((lambda a, b: a if a > b else b)(15, 7))

#tuple expression in lambda
z=lambda a, b:(a, b)
print(z(10, 20))
