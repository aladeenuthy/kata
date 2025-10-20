text = """No news is good news.
E.T. pHone home.
The road to Hell is pAved with good intentions.
An aPple a day keePs the doctor away.
ElementarY, my dear  WatsoN.
Mama always said life was like a box of chocolatEs. You never knoW what you're gonna get.
Crime  does not paY.
I have made this letter longer than usual because I lack the time to make it shorter.
Houston, we've had a problEm.
FrAnkly, my deaR, I don't give a damn.
"""
res = ""
text = text.split(" ")
print(text)
for word in text:
    if word == "":
        res += " "
    for character, n in zip(word, range(len(word))):
        if character.isupper() and n != 0 and word[n-1].islower():
            res += character
print(res)

