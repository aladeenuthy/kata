a = [1,2,2]
b = []
for x in b:
    if x in a:
        for z in range(a.count(x)):
            a.remove(x)
print(a)