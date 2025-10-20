names = ["Jacob", "Alex", "Jacob", "Alex", "Jacob", "Alex"]
res = ''
if len(names) == 0:
    res = "no one likes this"
if len(names) == 1:
    res = names[0] + " likes this"
elif len(names) == 2:
    res = names[0] + " and " + names[1] + " likes this"
elif len(names) == 1:
    res = names[0] + ", " + names[1] + " and " + names[2] + " likes this"
else:
    res = names[0] + ", " + names[1] + " and " + str((len(names) - 2)) + " others likes this"
