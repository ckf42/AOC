import AOCInit
import util

from collections import defaultdict, deque
import math


if __name__ != '__main__':
    exit()

# inp = """\
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """
# realCoor = {
#     1: (11, 20),
#     2: (10, 22),
#     3: (12, 20),
# }
# target = 7

inp = util.getInput(d=6, y=2026)
realCoor = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target = 2026

edges = defaultdict(set)
for line in inp.splitlines():
    tags = util.getInts(line, allowNegative=False)
    a = tags[0]
    for b in tags[1:]:
        edges[a].add(b)
        edges[b].add(a)
n = len(edges)
side = math.isqrt(n)

# part 1
corners = [
    k
    for k, v in edges.items()
    if len(v) == 2
]
visited = set()
buff = deque(corners)
x = 0
while len(buff) >= 1:
    for _ in range(len(buff)):
        x = buff.popleft()
        if x in visited:
            continue
        visited.add(x)
        for nb in edges[x]:
            if nb not in visited:
                buff.append(nb)
print(x)

# part 2
def shortestPathTree(source):
    dist = dict()
    q = deque({source})
    d = 0
    while (s := len(q)) != 0:
        for _ in range(s):
            x = q.popleft()
            if x in dist:
                continue
            dist[x] = d
            for nb in edges[x]:
                if nb not in dist:
                    q.append(nb)
        d += 1
    return dist

c0 = corners[0]
c0Dist = shortestPathTree(corners[0])
c1 = corners[1] if c0Dist[corners[1]] == side - 1 else corners[2]
c1Dist = shortestPathTree(c1)
# c0 -> (0, 0)
# c1 -> (side - 1, 0)
coors = dict()
for node in edges:
    # on node = (x, y),
    d0 = c0Dist[node]  # x + y
    d1 = c1Dist[node]  # side - 1 - x + y
    y = (d0 + d1 - side + 1) // 2
    x = d0 - y
    coors[node] = (x, y)

# a x + b = xx
# a y + c = yy
# or
# a y + b = xx
# a x + c = yy

# a * realCoor[1][0] + b = coors[1][0]
# a * realCoor[2][0] + b = coors[2][0]
a = (coors[1][0] - coors[2][0]) / (realCoor[1][0] - realCoor[2][0])
b = coors[1][0] - a * realCoor[1][0]
c = coors[1][1] - a * realCoor[1][1]
if (a * realCoor[3][0] + b, a * realCoor[3][1] + c) == coors[3]:
    ptr = (
        (coors[target][0] - b) / a,
        (coors[target][1] - c) / a,
    )
    print(ptr)
    print(','.join(map(lambda x: str(int(x)), ptr)))
else:
    # a * realCoor[1][1] + b = coors[1][0]
    # a * realCoor[2][1] + b = coors[2][0]
    a = (coors[1][0] - coors[2][0]) / (realCoor[1][1] - realCoor[2][1])
    b = coors[1][0] - a * realCoor[1][1]
    c = coors[1][1] - a * realCoor[1][0]
    if (a * realCoor[3][1] + b, a * realCoor[3][0] + c) == coors[3]:
        ptr = (
            (coors[target][1] - c) / a,
            (coors[target][0] - b) / a,
        )
        print(ptr)
        print(','.join(map(lambda x: str(int(x)), ptr)))
    else:
        print('huh?')

