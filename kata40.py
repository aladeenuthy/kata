order = "milkshakepizzachickenfriescokeburgerpizzasandwichmilkshakepizza"
correct_order = ["burger", "fries", "chicken", "pizza", "sandwich", "onionrings", "milkshake", "coke"]
start = 0
res = []
for x in correct_order:
    start = order.count(x)
    for y in range(start):
        res.append(x[0].upper() + x[1:])
print(res)