

a = 1927
b = 6426
a, b = str(a)[::-1], str(b)[::-1]
carriers, remainder = 0, 0
if len(b) > len(a):
    a += "0" * (len(b) - len(a))
else:
    b += "0" * (len(a) - len(b))
print(a)
print(b)
for index in range(0, len(a)):
    n = int(a[index]) + int(b[index]) + remainder
    if int(n) >= 10:
        carriers += 1
        remainder = int(str(n)[0])
    else:
        remainder = 0

print(carriers)
