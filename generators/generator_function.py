def squares(n):
    for i in range(n):
        yield i**2

for s in squares(4):
    print(s)
