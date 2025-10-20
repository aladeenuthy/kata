a = "abcdeFg"
b = "defgG"
res = ""
cp = a
a = list(a)
for x in b:
    for y in range(len(a)):
        a[y] = str(a[y])
        if x.lower() == a[y].lower() and a[y].isupper():
            a[y] = a[y].lower()
        elif x.lower() == a[y].lower() and a[y].islower():
            a[y] = a[y].upper()
else:
    b = list(b)
    for i in cp:
        for j in range(len(b)):
            b[j] = str(b[j])
            if i.lower() == b[j].lower() and b[j].isupper():
                b[j] = b[j].lower()
            elif i.lower() == b[j].lower() and b[j].islower():
                b[j] = b[j].upper()
    else:
        res = "".join(a) + "".join(b)
        print(res)