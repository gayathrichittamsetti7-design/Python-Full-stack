#creation of strings
s1="welocome to python"
print(s1)

# Using triple quotes (multi-line)
address = """          
#7-2,
sivalayam Street,
peddapuram,
kakinada,
Andhra Pradesh
"""
print(address)

#quotes inside quote
s2="welcome to 'python' programming"
s3='welocme to "python" programming'
print(s2)
print(s3)

#docstrings
def sample():
    """The above line gives s4 data"""
    s4="hello world"
    return s4
print(sample.__doc__)
print(sample())

#accessing string elements
s5="welcome to python"
print(s5[3])
print(s5[7])
print(s5[-1])

#slicing
s6="welcome to the world"
print(s6[1:5])
print(s6[0:10:2])
print(s6[:])
print(s6[::-1])
print(s6[-5:-1])


