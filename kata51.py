string = "84eh 108sse 104e 115eokp 116eh 109ero 104e 104dare"
string = string.split(" ")
res, t = "", ""
for word in string:
    word = list(word)
    for x in range(len(word)):
        if not str(word[x]).isalpha():
            t += word[x]
        else:
            k = word[x]
            word[x] = word[-1]
            word[-1] = k
            res += chr(int(t)) + "".join(word[x:]) + " "
            t = ""
            break
    else:
        res += chr(int(t)) + " "
        t = ""
