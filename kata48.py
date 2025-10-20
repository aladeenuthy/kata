import test
source_array = [5, 3, 1, 8, 0]
odd, ind = [], []
for x in range(len(source_array)):
    if source_array[x] % 2 != 0:
        odd.append(source_array[x])
        ind.append(x)
odd.sort()
for y in range(len(ind)):
    source_array[ind[y]] = odd[y]
print(source_array)

