s1="welcome to python"
print(s1.startswith("welcome"))
print(s1.endswith("python"))
print(s1.isalpha())
print("welcometopython".isalpha())
print("1hello".islower())         
print("HELLO".isupper())         
print("Hello World".istitle()) 

#case conversion methods
s2 = "Welcome to python"
print(s2.upper())
print(s2.lower())
print(s2.swapcase())
print(s2.title())
print(s2.capitalize())

#length and count
s3="hello world"
print(len(s3))
print(s3.count('o'))
print(s3.count('o', 6))

#replace
s4="hello world"
b=s4.replace("world", "rk")
print(s4)
print(b)

#split and join 
#split-breaking string into list
s5="hello guys"
print(s5.split())
print(s5.split('u'))

#join()-joins iterable with separator
s6="welcome class"
print('*'.join(s6))
words=["welcome", "class"]
print('*'.join(words))
tuple_words=("welcome", "class")
print('.'.join(tuple_words))

#strip
s7="rama"
print(len(s1))
print(len(s7.strip()))
print(s7.strip())

#enumerate
s8="rama"
for i in enumerate(s8):
    print(i)
