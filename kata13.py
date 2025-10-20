strin = "codewars"
res = ''
res2 = ""
final = []
for x, y in zip(range(len(strin)), range(len(strin))):
    if x % 2 == 0:
        res += strin[x].upper()
    else:
        res += strin[x]
    if y % 2 != 0:
        res2 += strin[y].upper()
    else:
        res2 += strin[y]
else:
    final.append(res)
    final.append(res2)
    print(final)