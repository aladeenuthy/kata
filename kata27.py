s = 'abssb'
res = ""
ans = ""
for x, y in zip(s, s[1:]):
    if ord(y) >= ord(x):
        res += x
    else:
        res += x + " "
if ord(s[-1]) >= ord(res[-1]):
    res += s[-1]
res = res.split(" ")
for x in res:
    if len(x) > len(ans):
        ans = x

