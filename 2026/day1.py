import heapq
from collections import Counter

with open("day1.txt") as f:
    inp = f.read().splitlines()


# part 1
c = Counter(int(line) for line in inp)

l = [(v, k) for k, v in c.items()]

h = []

for item in l:
    heapq.heappush(h, item)
    if len(h) > 3:
        heapq.heappop(h)

print(h[0][1] * h[1][1] * h[2][1])

# part 2
h = []

for item in l:
    heapq.heappush_max(h, item)
    if len(h) > 3:
        heapq.heappop_max(h)

print(h[0][1] * h[1][1] * h[2][1])

"""
Time:  O(n)
Space: O(n)
"""
