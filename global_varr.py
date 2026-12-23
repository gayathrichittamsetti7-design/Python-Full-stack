#using global keyword
x="awesome"
def myfunc():
    global x
    x="fanstatic"
    print("python is " + x)
myfunc()
print("python is " + x)

#accessing global variable using globals()
a = 10
def sample():
    a = 20
    print(a)              # local
    print(globals()['a']) # global

sample()

