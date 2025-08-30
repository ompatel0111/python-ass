def factr(n):
    if n <2:
        return 1
    else:
        return n * factr(n-1)
result = factr(5)
print(result)