alphabets = "abcdefghijklmnopqrstuvwxyz"
s = 'hxhtfyvfrvrsjyfvirissjssnujrm'
res = ""
n = 0
for x in s:
    if s.count(x) > n:
        n = s.count(x)
for y in alphabets:
    if y in s:
        if s.count(y) != n:
            res += y * (n - s.count(y))
    else:
        res += y * n
print(res)
