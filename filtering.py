#filter age using filter()
ages=[10, 20, 30, 4, 5, 9]
def sample(x):
    if x > 18:
        return True
    else:
        return False
result = filter(sample, ages)
print(list(result))
            
#filtering vowels using filter()
sequence=['g', 'e', 'e', 'j', 'k', 's', 'p', 'r']
def fun(i):
    vowels=['a', 'e', 'i', 'o', 'u']
    return i in vowels
result = filter(fun, sequence)
print(list(result))

#filtering dictionary items
d={1:"rama", 2:"krishna", 3:"gopal", 4:"rambabu"}
print(list(filter(lambda i: i[0] % 2 ==0, d.items())))
