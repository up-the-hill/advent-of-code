import math
from collections import Counter

with open("day2.txt") as f:
    inp = f.read().strip()

# part 1
# pattern = ['r', 'o', 'y', 'g', 'b', 'v']
pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
n = len(pattern)

res = 0
curr = pattern["r"]

for next_waypoint in inp:
    nxt = pattern[next_waypoint]
    if nxt == curr:
        move = n
    else:
        move = (n + nxt - curr) % n
    res += move
    curr = nxt

print(res)
"""
Time:  O(n)
Space: O(1)
"""

# part 2
c = Counter(inp)

# the highest value jump would be to the same color waypoint, i.e. 6
# so we keep jumping to the same until we run out, then jumping to one lower at a distance of 5
# this can therefore be calculated using simple maths in O(1) time

res = (
    (math.fsum(c.values()) * n) - (n - 1)
)  # jumps of 6 for every waypoint, except for the 5 times we have to jump to a lower value waypoint

print(res)

"""
Time:  O(n)
Space: O(1) [for a fixed number of waypoints, which we have for this scenario(6)]
"""
