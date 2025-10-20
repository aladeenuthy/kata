alphabets = "abcdefghijklmnopqrstuvwxyz"
message = "nomoretears"
code = [15, 17, 14, 17, 19, 7, 21, 7, 2, 20, 20]
res = [abs(code[x] - (alphabets.find(message[x]) + 1)) for x in range(len(code))]
t = [str(y) for y in code]
test = ""
v = ""
total = ""
for n in res:
    test += str(n)
    v = test * len(code)
    v = v[0:len(code)]
    for j in range(len(code)):
        total += str((alphabets.find(message[j])+1) + int(v[j]))
    if total == "".join(t):
        print(test)
        break
    total = ""

