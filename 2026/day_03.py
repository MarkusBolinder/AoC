data = open(0).read().strip()
lines = data.split("\n")

grid = [[x for x in line] for line in lines]
rows = len(grid)
cols = len(grid[0])


for line in lines:
    pass

trees = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "#"]

def solve(part2=False):
    t = 0
    for i, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[i + 1:]:
            dr = r2 - r1
            dc = c2 - c1
            if not part2 and dc != 0:
                continue
            r3 = r1 + dc
            c3 = c1 - dr
            r4 = r2 + dc
            c4 = c2 - dr
            if not (
                0 <= r3 < rows and 0 <= r4 < rows and
                0 <= c3 < cols and 0 <= c4 < cols
            ):
                continue
            if grid[r3][c3] == "#" and grid[r4][c4] == "#":
                t += 1
    if part2:
        t >>= 1
    return t


p1 = solve()
p2 = solve(True)

print("p1 =", p1)
print("p2 =", p2)