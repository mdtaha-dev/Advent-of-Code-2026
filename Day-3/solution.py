# Read input
grid = []

with open("input.txt", "r") as file:
    for line in file:
        grid.append(line.strip())

rows = len(grid)
cols = len(grid[0])

count = 0

for r in range(rows):
    for c in range(cols):

        if grid[r][c] == "#":

            for d in range(1, min(rows - r, cols - c)):

                top_left = grid[r][c]
                top_right = grid[r][c + d]
                bottom_left = grid[r + d][c]
                bottom_right = grid[r + d][c + d]

                if (top_left == "#" and
                    top_right == "#" and
                    bottom_left == "#" and
                    bottom_right == "#"):

                    count += 1

print(count)