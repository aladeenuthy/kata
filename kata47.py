num = None
num = str(num)
num = num.replace("-", "")
res = ""
if num != "None":
    for x in range(len(num)):
        if int(num[x]) % 2 != 0:
            res = res + "-" + num[x] + "-"
        else:
            res += num[x]
else:
    res += num
res = res.strip("-")
res = res.replace("--", "-")
print(res)