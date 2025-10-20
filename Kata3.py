

def dig_pow(n, p):
    num = n
    op = 0
    for x, y in zip(str(num), range(len(str(num)))):
        op += int(x) ** (p + y)
    else:
        for j in range(1000000):
            if (num * j) == op:
                return j
                break
        else:
            return -1


print(dig_pow(92, 1))