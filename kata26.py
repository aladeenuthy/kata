def encode(n,strng):
    res = [x for x in range(len(strng)) if strng[x] == " "]
    for times in range(n):
        strng = strng.replace(" ", "")
        strng = strng[-n:] + strng[0: -n]
        strng = list(strng)
        for space in res:
            strng.insert(space, " ")
        else:
            strng = "".join(strng)
            strng = strng.split(" ")
            for pos in range(len(strng)):
                shift_el = n % len(strng[pos])
                if shift_el > 0:
                    strng[pos] = strng[pos][-shift_el:] + strng[pos][0: -shift_el]
            else:
                strng = " ".join(strng)
    else:
        print(f"{n} " + strng)


def decode(strng):
    n = int(strng[0: strng.find(" ")])
    strng = strng[strng.find(" ") + 1:]
    res = [x for x in range(len(strng)) if strng[x] == " "]
    strng = strng.split(" ")
    for times in range(n):
        for x in range(len(strng)):
            shift_el = n % len(strng[x])
            if shift_el > 0:
                strng[x] = strng[x][shift_el:] + strng[x][0:shift_el]
        else:
            strng = "".join(strng)
            strng = strng[n:] + strng[0: n]
            strng = list(strng)
            for space in res:
                strng.insert(space, " ")
            strng = "".join(strng)
            strng = strng.split(" ")
    else:
        return " ".join(strng)


print(decode("10 hu fmo a,ys vi utie mr snehn rni tvte .ysushou teI fwea pmapi apfrok rei tnocsclet"))