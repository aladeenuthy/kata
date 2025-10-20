e = {
    "a": "1", "e": "2", "i": "3", "o": "4", "u": "5"
}
d = {value: key for (key, value) in e.items()}


def encode(st):
    st = st.split()
    res = []
    for elements in st:
        for element in elements:
            elements = elements.replace(element, e.get(element, element))
        else:
            res.append(elements)
    else:
        return " ".join(res)


def decode(st):
    st = st.split()
    res = []
    for elements in st:
        for element in elements:
            elements = elements.replace(element, d.get(element, element))
        else:
            res.append(elements)
    else:
        return " ".join(res)


print(decode("H4w 1r2 y45 t4d1y?"))
