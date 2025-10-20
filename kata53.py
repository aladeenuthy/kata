size = 4
final = []
t = [x for x in range(1, size + 1)]
for y in range(1, size + 1):
    final.append([y*element for element in t])
print(final)
columns = []
# another way
for i in range(1,size+1):
    rows = []
    for j in range(1,size+1):
        rows.append(i*j)
        print(rows)
    columns.append(rows)
    print(columns)