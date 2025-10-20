

people = "two words"
res, people = [], list(people)
for x in range(len(people)):
    if people[x] != " ":
        people[x] = people[x].upper()
        res.append("".join(people))
        people[x] = people[x].lower()
print(res)
def myfunc(*args, **kwargs):
    print(args)
    print(kwargs)

