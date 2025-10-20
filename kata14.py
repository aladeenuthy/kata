text = "The more he saw the less he spoke"
text = text.split()
final = []
for element in text:
    element = list(element)
    element[0] = str(ord(element[0]))
    if len(element) > 2:
        element[1], element[-1] = element[-1], element[1]
    final.append("".join(element))
else:
    print(" ".join(final))
