phrase = 'Hello Everyone'
phrase, res, vowels = phrase.split(" "), [], "aeiou"
for word in phrase:
    if word[0].lower() in vowels:
        res.append("eek")
    else:
        res.append("ook")
print(" ".join(res).capitalize() + ".")
print("test".capitalize())