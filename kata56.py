arr = [5, 3, 6, 10, 5, 2, 2, 1]
track_sum = [sum(arr)]


def remove_extra(lis):
    swap = []
    sm = 0
    for el in lis:
        if el not in swap:
            swap.append(el)
            sm += el
    track_sum.append(sm)
    return swap


arr = remove_extra(arr)
arr = sorted(arr, reverse=True)
res = [arr[x] - arr[x+1] for x in range(len(arr)-1)]
track_sum.append(sum(res))
res = remove_extra(res)
final = [track_sum, res]
print(final)