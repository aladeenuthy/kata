alphabets = "abcdefghijklmnopqrstuvwxyz"
phrase = "horum omnium fortissimi sunt belgae"
shift = 0
phrase = phrase.lower()
res = ''
for character in phrase:
    if character == " ":
        shift += 1
        res += " "
    else:
        if alphabets.index(character) + shift > 25 :
            res += alphabets[(alphabets.index(character) + shift) % 26]
        else:
            res += alphabets[shift + alphabets.index(character)]
print(res)
print(chr(32))