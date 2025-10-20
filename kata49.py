inp =  [9, 5, 4, 7, 6, 3, 8]
final, res = [], []
final.append(inp)
while True:
    if len(inp) % 2 != 0:
        res.append(inp[-1])
        inp = inp[0:-1]
    for x in range(len(inp)):
        if x % 2 == 0:
            res.append(max(inp[x], inp[x+1]))
    else:
        inp = res
        final.append(res)
        if len(res) == 1:
            break
        res = []
print(final)
