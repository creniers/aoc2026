grid = []

with open("./input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))

nb_squares = 0

len_j = len(grid)
len_i = len(grid[0])

for j, line in enumerate(grid):
    for i, col in enumerate(line):
        if grid[i][j] != "#":
            continue
        for i2 in range(i + 1, len_i):
            # On trouve un deuxième point pour notre carré, puis les deux autres
            diff_i = i2 - i
            if grid[i2][j] == "#" \
                and j + diff_i < len_j\
                and grid[i][j + diff_i] == "#" \
                and grid[i2][j + diff_i] == "#":
                    nb_squares += 1

print(nb_squares)
