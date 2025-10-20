def tongues(code):
    vowels = "aiyeou"
    consonants = 'bkxznhdcwgpvjqtsrlmf'
    res = ""
    for x in code:
        if x.lower() in vowels:
            position = vowels.find(x.lower()) - 3
            if position < 0:
                position = position + len(vowels)
            if x.isupper():
                res += vowels[position].upper()
            else:
                res += vowels[position]
        elif x.lower() in consonants:
            position = consonants.find(x.lower()) - 10
            if position < 0:
                position = position + len(consonants)
            if x.isupper():
                res += consonants[position].upper()
            else:
                res += consonants[position]
        else:
            res += x
    return res


print(tongues('Ita dotf ni dyca nsaw ecc.'))