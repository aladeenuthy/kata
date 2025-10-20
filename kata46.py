strng = 'j lr  h sx m e t z  o    y  ad  u   c'
res, count, previous_alphabet, no_of_spaces, strng = [], 0, 0, 0, strng.strip(" ")
for x in range(len(strng)):
    if strng[x] != " ":
        count, previous_alphabet = strng[previous_alphabet:x].count(" "), x
        for y in strng[x + 1:]:
            if y == " ":
                count += 1
            else:
                break
        if count > no_of_spaces:
            res.clear()
            res.append(strng[x])
        elif count == no_of_spaces: res.append(strng[x])
        if count > no_of_spaces:
            no_of_spaces = count
        count = 0
print(res)