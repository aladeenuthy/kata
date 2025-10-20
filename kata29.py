s = "raydarm"
res = ""
ch = ""
if s == s[::-1]:
    print("OK")
else:
    s = list(s)
    for x in range(len(s)):
        ch = s[x]
        s[x] = "*"
        res = "".join(s)
        print(res)
        res = res.replace("*", "")
        if res == res[::-1]:
            print(res)
            print("remove one")
            break
        s[x] = ch
    else:
        print("not possible")