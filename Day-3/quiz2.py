grid = []

with open("input.txt", "r") as file:
    for line in file:
        grid.append(line.strip())

rows = len(grid)
cols = len(grid[0])

trees = []

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            trees.append((r, c))

count = 0

for r, c in trees:
    for x, y in trees:
        if (r, c) == (x, y):
            continue

        dx = x - r
        dy = y - c

        p3 = (x - dy, y + dx)
        p4 = (r - dy, c + dx)

        if (p3[0] >= 0 and p3[0] < rows and
            p3[1] >= 0 and p3[1] < cols and
            p4[0] >= 0 and p4[0] < rows and
            p4[1] >= 0 and p4[1] < cols):

            if grid[p3[0]][p3[1]] == "#" and grid[p4[0]][p4[1]] == "#":
                count += 1

print(count // 4)