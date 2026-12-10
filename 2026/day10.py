import AOCInit
import util

import heapq as hq
from collections import deque

if __name__ != "__main__":
    exit()


inp = util.getInput(d=10, y=2026)

grids = [util.asGrid(g) for g in inp.split("\n\n")]

total_part1 = 1
total_part2 = 1
for g, n, m in grids:
    robots = [(i, j) for i in range(n) for j in range(m) if g[i][j] == "@"]
    shelters = [(i, j) for i in range(n) for j in range(m) if g[i][j] == "S"]
    nr = len(robots)
    # part 1
    dists = dict()
    for rb in robots:
        dist = dict()
        q = deque([rb])
        d = 0
        while (s := len(q)) != 0:
            for _ in range(s):
                x, y = q.popleft()
                dist[(x, y)] = d
                for i, j in util.nearby2DGridPts((x, y), (n, m)):
                    if g[i][j] in ".S@" and (i, j) not in dist:
                        q.append((i, j))
            d += 1
        for sh in shelters:
            dists[rb] = {sh: dist[sh] for sh in shelters if sh in dist}
        assert len(dists[rb]) == 1
    total_part1 *= sum(tuple(dists[rb].values())[0] for rb in robots)

    # part 2
    hmap = [None for _ in range(nr)]
    for i, rb in enumerate(robots):
        dist = dict()
        sh = list(dists[rb].keys())[0]
        q = deque([sh])
        d = 0
        while (s := len(q)) != 0:
            for _ in range(s):
                pt = q.popleft()
                if pt in dist:
                    continue
                dist[pt] = d
                for x, y in util.nearby2DGridPts(pt, (n, m)):
                    if g[x][y] != "#" and (x, y) not in dist:
                        q.append((x, y))
            d += 1
        hmap[i] = dist
    h = [(0, 0, tuple(coor for rb in robots for coor in rb))]
    visited = set()
    while len(h) != 0:
        _, d, state = hq.heappop(h)
        if all((state[i * 2], state[i * 2 + 1]) in shelters for i in range(nr)):
            total_part2 *= d
            break
        if state in visited:
            continue
        visited.add(state)
        lstate = list(state)
        for dx, dy in util.integerLattice(2, 1):
            moved = list()
            for i in range(nr):
                xx, yy = state[i * 2] + dx, state[i * 2 + 1] + dy
                if g[xx][yy] != "#":
                    moved.append(i)
                    lstate[i * 2] = xx
                    lstate[i * 2 + 1] = yy
            tstate = tuple(lstate)
            if tstate not in visited:
                hq.heappush(
                    h, (d + 1 + max(hmap[i][(lstate[i * 2], lstate[i * 2 + 1])] for i in range(nr)), d + 1, tstate)
                )
            for i in moved:
                lstate[i * 2] = state[i * 2]
                lstate[i * 2 + 1] = state[i * 2 + 1]

print(total_part1)
print(total_part2)
