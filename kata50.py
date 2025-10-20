args = [-3, -2, -1, 2, 10, 15, 16, 18, 19, 20]
count, res, t, k = 0, "", "", 1
for x, y in zip(args, range(len(args))):
    for z in args[y + 1:]:
        if x + k == z:
            count += 1
            t = z
            k += 1
        else:
            break
    if count >= 2:
        del args[y:args.index(t)]
        res += str(x) + "-" + str(t) + ","

    else:
        res += str(x) + ","
    count, k, t = 0, 1, ""
print(res[:-1])

"-6,-3-1,3-5,7-11,14,15,17-20"
'-3--1,2,10,15,16,18-20'