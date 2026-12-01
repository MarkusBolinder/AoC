from collections import Counter

data = open(0).read().strip()
lines = data.split("\n")

t = sorted(list(Counter(map(int, lines)).items()), key=lambda x: x[1])
p1 = t[-1][0] * t[-2][0] * t[-3][0]
p2 = t[0][0] * t[1][0] * t[2][0]

print("p1 =", p1)
print("p2 =", p2)