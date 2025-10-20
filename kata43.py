import math

n = 1124
century = n / 100
res = str(math.ceil(century))
if math.ceil(century) in [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]:
    print(res + "th")
else:
    if res[-1] == "1":
        print(res + "st")
    elif res[-1] == "2":
        print(res + "nd")
    elif res[-1] == "3":
        print(res + "rd")
    else:
        print(res + "th")
