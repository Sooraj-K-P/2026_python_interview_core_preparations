def gen_range(n):
    i = 0
    while i < n:
        yield i
        i += 1

g = gen_range(5)
print(next(g))  # 0
for x in g:
    print(x)    # 1 2 3 4
