
def find_outlier(integers):
    even = 0
    for x in integers[0:3]:
        even += 1 if x % 2 == 0 else 0
    if even > 1:
        for y in integers:
            if y % 2 != 0:
                return y
    else:
        for z in integers:
            if z % 2 == 0:
                return z


print(find_outlier([160, 3, 1719, 19, 11, 13, -21]))