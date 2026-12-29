def square_root(x):
    number = 0
    while (number + 1) * (number + 1) <= x:
        number = number + 1
    return number


print(square_root(4))
print(square_root(8))
