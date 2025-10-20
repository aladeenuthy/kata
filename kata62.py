s = '88Bifk8hB8BB8BBBB888chl8BhBfd'
s = list(s)
x = 3
res, count = "", 0
for x in range(len(s)-1):
    if s[x] == "8" and s[x+1] == "B":
        res += "8B"
        count += 2
        s[x], s[x+1] = "*", "*"
    elif s[x] == "B" and s[x+1] == "8":
        res += "B8"
        count += 2
        s[x], s[x+1] = "*", "*"

print(res)
