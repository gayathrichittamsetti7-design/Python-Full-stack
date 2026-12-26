#nested function 

#example-1
def outer_fun():
    print("inside outer function")
    def inner_fun():
        print("inside inner function")
    inner_fun()
outer_fun()

#returing inner function
def outer_fun():
    print("Inside outer function")
    def inner_fun():
        print("inside inner function")
    return inner_fun()
x=outer_fun()

