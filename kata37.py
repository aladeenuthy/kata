arry = ["Woolloomooloo","flooddoorroommoonlighters","chuchchi"]
final = []
for x in arry:
    res = x[0]
    for y in range(len(x)):
        if x[y] != res[-1]:
            res += x[y]
    else:
        final.append(res)
print(final)