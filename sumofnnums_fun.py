#sum of natural numbers
def sum_of_n_nums(n):
    if n <= 1:
        return n 
    else:
        return n + sum_of_n_nums(n - 1)
print(sum_of_n_nums(5))
            