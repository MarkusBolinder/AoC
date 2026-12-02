from collections import Counter


data = open(0).read().strip()
colors = "roygbv"
n = len(colors)

p1 = 0
current = "r"
for i, c in enumerate(data):
    step = colors.index(c) - colors.index(current)
    if step <= 0:
        step += n
    current = c
    p1 += step

instructions = Counter(data)
p2 = 0
offset = 0
optimal_order = "r" + "vbgyo"
last = "r"
for i, c in enumerate(optimal_order):
    amount = instructions.get(c, 0)
    if amount == 0:
        continue
    offset = n - (i - optimal_order.index(last))
    p2 += offset + n * (amount - 1)
    last = c

print("p1 =", p1)
print("p2 =", p2)