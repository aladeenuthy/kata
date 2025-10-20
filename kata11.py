string = "sTreSS"
res = ""
string_l = string.lower()
for ch in string:
    if ch != " ":
        res = ch
        if string_l.count(ch.lower()) > 1:
            res = ""
        else:
            break

print(res)
