n = 942
res = 0
while True:
    n = str(n)
    n = list(n)
    for x in n:
        res += int(x)
    else:
        if len(str(res)) > 1:
            n = res
            res = 0
        elif len(str(res)) == 1:
            break
print(res)