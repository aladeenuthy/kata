array1 = [-161, -144, -144, -121, -11, 19, 19, 19]
array2 = [121, 361, 361, 361, 14641, 20736, 20736, 25921]
if type(array2) is list and type(array1) is list:
    array1.sort()
    array2.sort()
    res = True
    for x, y in zip(array1, array2):
        if x * x != y:
            res = False
            break
    print(res)
else:
    print("false")
