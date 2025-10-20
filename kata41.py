leaderboard = ['Bob', 'Larry', 'Kevin', 'Jack', 'Max']
changes = ['Max +3', 'Kevin -1', 'Kevin +3']
for x in changes:
    v = x[0:x.find(" ")]
    operation = x[x.find(" ") + 1]
    c = leaderboard.index(v)
    leaderboard.remove(v)
    if operation == "+":
        leaderboard.insert(c - int(x[x.find(" ") + 2]), v)
    else:
        leaderboard.insert(c + int(x[x.find(" ") + 2]), v)
print(leaderboard)
