def modify_list(x):
    x.append(100)
    print("inside function:", x)
a=[1, 2, 3]
modify_list(a)
print("outside function:",a)
    