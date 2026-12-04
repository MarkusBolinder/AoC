data = open(0).read().strip()
lines = data.split("\n")

def solve(barcode):
    n = len(barcode)
    for i in range(1, n + 1):
        instructions = [False] * i
        ok = True
        for j, c in enumerate(barcode):
            if c == "?":
                continue
            k = j % i
            if not instructions[k]:
                instructions[k] = c
            elif instructions[k] != c:
                ok = False
                break
        if ok:
            return i
    return n

p1 = sum(solve(barcode) for barcode in lines)
p2 = solve("".join(lines))

print("p1 =", p1)
print("p2 =", p2)