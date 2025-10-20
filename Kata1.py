message = input("> ")
res2 = ''
res = message.split(" ")
for word in res:
    if len(word) >= 5:
        res2 = word[::-1]
        message = message.replace(word, res2)
else:
    print(message)