#printing stars
#ascending order
def fun(num):
    print('*' * num)
    if num == 5:
        return
    fun(num +  1)
fun(1)

#descending order
def fun(num):
    print('*' * num)
    if num == 1:
        return
    fun(num -1)
fun(5)
        
