input_list = [
    "http://www.google.en/?x=jsdfkj",
    "http://www.google.de/?x=jsdfkj",
    "http://www.google.com/?x=jsdfkj",
    "http://www.google.org/?x=jsdfkj",
    "http://www.google.gov/?x=jsdfkj",
]
com, gov, org, other,final = [], [], [], [], []
for x in input_list:
    if ".com" in x:
        com.append(x)
    elif ".gov" in x:
        gov.append(x)
    elif ".org" in x:
        org.append(x)
    else:
        other.append(x)
other.sort()
final.extend(com)
final.extend(gov)
final.extend(org)
final.extend(other)
print(final)
