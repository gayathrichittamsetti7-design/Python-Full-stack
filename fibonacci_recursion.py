#fibonacci series using recursion
def fib(n):
    if n <= 1:
        return n 
    else:
        return fib(n - 1) + fib(n - 2)
print(fib(6))
for i in range(6):
    print(fib(i))


    