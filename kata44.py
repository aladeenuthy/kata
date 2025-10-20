s = "(first group) (second group) (third group)"
ind_1, ind_2 = [], []
for x in range(len(s)):
    if s[x] == "(":
        ind_1.append(x)
    elif s[x] == ")":
        ind_2.append(x)
for x in range(len(ind_1)):
    s = s.replace(s[ind_1[x]: ind_2[x]], "*" * len(s[ind_1[x]: ind_2[x]]))
s = s.replace("*", "")
s = s.replace(")", "")
print(s)