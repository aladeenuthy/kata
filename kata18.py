s = "The quick brown fox jumps over the lazy dog."
s = s.lower()
res = []
for x in s:
    if x.isalpha() and x not in res:
        res.append(x)
res.sort()
print(res)
for y in range(len(res)):
    res[y] = str(s.count(res[y])) + res[y]
print("".join(res))
