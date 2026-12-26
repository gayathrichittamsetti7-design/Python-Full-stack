#infinite recursion 
def welcome():
    print("Hello, Welcome to Python")
    welcome()  # function calls infinitely 
welcome()


#controlled recursion
def sample():
    print("Welcome to Janahita\n")
    print("press 1 to call function again")
    print("press 0 to exit\n")

    choice = int(input("enter your choice"))
    if choice==1:
        sample()
    else:
        exit(0)
sample()

