array1 = [3,2,6,6]
array2 = [-7,2,2,8]
new_array1, new_array2 = [str(x) for x in array1], [str(x) for x in array2]
n1, n2 = int("".join(new_array1)), int("".join(new_array2))
sum = n1 + n2
sum = list(str(sum))
if sum[0] == "-":
    sum[0], sum[1] = sum[0] + sum[1], ""
res = [int(y) for y in sum if y != ""]
print(res)
