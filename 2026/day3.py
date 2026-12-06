import math
from collections import Counter

with open("day3.txt") as f:
    inp = f.read()


# part 1
def count_squares(x, y, grid) -> int:
    if grid[x][y] != "#":
        return 0

    res = 0
    diag = 1

    # move along diagonal, and check if a square exists for the original
    # point and the found tree on that diagonal
    # you only have to ever move in 1 diagonal on one direction, to avoid dupes
    while x + diag < len(grid) and y + diag < len(grid[0]):
        if grid[x + diag][y + diag] == "#":
            res += grid[x + diag][y] == "#" and grid[x][y + diag] == "#"
        diag += 1

    return res


grid = [list(line) for line in inp.splitlines()]
res = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        res += count_squares(i, j, grid)

print(res)

"""
Time:  O(n^3) for nxn grid
Space: O(1)
"""
