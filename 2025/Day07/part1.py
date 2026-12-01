file_path = "data.txt"

grid = [list(l) for l in open(file_path).read().splitlines()]

seed_index = list(grid[0]).index("S")
grid[1][seed_index] = "|"

splits = 0
for i in range(len(grid) - 1):
    for j in range(len(grid[0])):
        if grid[i][j] == "|":
            if grid[i + 1][j] == "^":
                splits += 1

                if j - 1 >= 0:
                    grid[i + 1][j - 1] = (
                        "|" if grid[i + 1][j - 1] == "." else grid[i + 1][j - 1]
                    )
                if j + 1 < len(grid[0]):
                    grid[i + 1][j + 1] = (
                        "|" if grid[i + 1][j + 1] == "." else grid[i + 1][j + 1]
                    )
            elif grid[i + 1][j] == ".":
                grid[i + 1][j] = "|"
print(splits)
