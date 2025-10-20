message = input("> ").lower()
final = ""
for word in message:
    if message.count(word) > 1 and word not in final:
        final += word
    else:
        pass
else:
    print(len(final))
