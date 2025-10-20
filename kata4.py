
def pig_it(text):
    message = text
    message = message.split()
    res = ""
    final = ""
    for word in message:
        c = word[0]
        res = word[1:] + c
        if word != "!" and word != "?":
            res = word[1:] + c + "ay"
        final = final + " " + res
    else:
        return final[1:]


print(pig_it("Lux in tenebris lucet"))