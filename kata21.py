text = "e e e e DDD ddd DdD: ddd ddd aa aA Aa, bb cc cC e e e"
text = text.lower()
sym = ".,/)(*@#$%!?><_+^%|"
res = []
temp = 0
final = []
for x in sym:
    if x in text: text = text.replace(x, "")
text = text.split()
if len(text) > 0:
    for element in text:
        if str(text.count(element)) + " " + element not in res and element != "'" and element != "'''": res.append(str(text.count(element)) + " " + element)
    for y in range(len(res)):
        for z in range(y + 1, len(res)):
            if int(res[y][0:res[y].find(" ")]) < int(res[z][0: res[z].find(" ")]):
                temp = res[y]
                res[y] = res[z]
                res[z] = temp
    final = [el[el.find(" ") + 1:] for el in res[0:3]]
    print(final)
else:
    print(res)
