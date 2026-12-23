#normal arguments
def variableargus(a):
    print(a)
variableargus(10)

#using *argus
def variableargus(*a):
    print(a)
variableargus(10, 35.2, "python")

#using **kwargus
def variableargus(**a):
    print(a)
variableargus(name="rama", age=24)

#iterating over *args
def variableargus(*a):
    print("elements are:")
    for z in a:
        print(z)
variableargus(10, 20, 30, 40)

#using * and ** in function calls
def sample(a, b, c):
    print(a, b, c)
l=[10, 20, 30]
sample(*l) 
s={10, 20, 30}
t=(10, 20, 30)
sample(*s)
sample(*t)
d={'a': '10', 'b':'20', 'c':'30'}
def sample(**s):
    print(s)
sample(**d) 
      