s = 'euQJFrscQUKjipg:iszVmGx,egO.'
res = ''
b = bin(79581)
b = b[2:] * len(s)
b = list(b[0:len(s)])
for x in range(len(s)):
    if not s[x].isalpha():
        b.insert(x, " ")
b = "".join(b[0:len(s)])
print(s)
print(b)
for y in range(len(s)):
    if b[y] != " ":
        if int(b[y]) == 1:
            if s[y].isalpha():
                if s[y].isupper():
                    res += s[y].lower()
                else:
                    res += s[y].upper()
            else:
                res += s[y]
        else:
            res += s[y]
    else:
        res += s[y]

print(res)
'EuQjfrSCQukjIPG:iSZVmgX,eGo.'