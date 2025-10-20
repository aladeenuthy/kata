message = "racer"
message_lis = ['crazer', 'carer', 'racar', 'caers', 'racer']
res = []
for elements in message_lis:
    if len(message) == len(elements):
        for element in elements:
            if element in message and elements.count(element) == message.count(element):
                pass
            else:
                break
        else:
            res.append(elements)
else:
    print(res)