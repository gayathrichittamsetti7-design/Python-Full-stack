a=int(input("enter first number:"))
b=int(input("enter second number:"))
op=input("enter operator(+, -, *, /):")
if op == "+":
    result = a+b
elif op == "-":
    result = a-b
elif op == "*":
    result = a*b
elif op == "/":
    result = a/b
else:
    print("INVALID OPERATOR")
    result = None 

if result is not None:
    print("result:", result)                    
