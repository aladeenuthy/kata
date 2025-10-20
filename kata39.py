def instrumental(word):
    front_vowel = "eéiíöőüű"
    back_vowel = "aáoóuú"
    digraphs = ["sz", "zs", "cs"]
    vowel = "aeiou"
    res = ''
    v = ""
    if word[-1] in front_vowel + back_vowel:
        if word[-1] in front_vowel:
            if front_vowel.find(word[-1]) % 2 == 0 :
                res = word[0:-1] + front_vowel[front_vowel.find(word[-1]) + 1] + "vel"
            else:
                res = word[0:-1] + front_vowel[front_vowel.find(word[-1])] + "vel"
        else:
            if back_vowel.find(word[-1]) % 2 == 0:
                res = word[0:-1] + back_vowel[back_vowel.find(word[-1]) + 1] + "val"
            else:
                res = word[0:-1] + back_vowel[back_vowel.find(word[-1])] + "val"
    else:
        for x in word:
            if x in front_vowel + back_vowel:
                v = x
        if word[-2:] in digraphs:
            if v in front_vowel:
                res = word[0:-2] + word[-2] * 2 + word[-1] + "el"
            else:
                res = word[0:-2] + word[-2] * 2 + word[-1] + "al"
        else:
            if v in front_vowel:
                res = word + word[-1] + "el"
            else:
                res = word + word[-1] + "al"
    return res


print(instrumental("fa"))