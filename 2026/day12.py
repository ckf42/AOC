import AOCInit
import util

from collections import deque
import heapq as hq

if __name__ != "__main__":
    exit()

inp = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

inp = util.getInput(d=12, y=2026)

# part 1
rooms = dict()
conns = dict()  # tag -> ptDir -> tileCoor -> tuple[nextTileCoor, newPtDir, dist]
n, m = 0, 0
dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
for part in inp.split("\n" * 3):
    sects = part.split("\n" * 2)
    name = sects[0].split(" ", maxsplit=1)[1][1]
    rec, n, m = util.asGrid(sects[1])
    mund, nn, mm = util.asGrid(sects[2])
    assert n == m
    assert n == nn and m == mm
    assert all(mund[0][i] == ("." if i == m // 2 else "#") for i in range(m))
    assert all(mund[n - 1][i] == ("." if i == m // 2 else "#") for i in range(m))
    assert all(mund[i][0] == ("." if i == n // 2 else "#") for i in range(n))
    assert all(mund[i][m - 1] == ("." if i == n // 2 else "#") for i in range(n))
    openings = [(0, m // 2), (n - 1, m // 2), (n // 2, 0), (n // 2, m - 1)]
    conn = dict()
    for (i, j), ptDir in zip(openings, dirs):
        q = deque([(i, j)])
        dists = dict()
        d = 0
        while (s := len(q)) != 0:
            for _ in range(s):
                x, y = q.popleft()
                if (x, y) in dists:
                    continue
                dists[(x, y)] = d
                for dx, dy in util.integerLattice(2, 1):
                    xx, yy = x + dx, y + dy
                    if (
                        (xx, yy) not in dists
                        and 0 <= xx < n
                        and 0 <= yy < m
                        and mund[xx][yy] == "."
                    ):
                        q.append((xx, yy))
            d += 1
        if ptDir not in conn:
            conn[ptDir] = dict()
        res = tuple(
            (p, d, dists[p])
            for p, d in zip(openings, dirs)
            if p != (i, j) and p in dists
        )
        if len(res) != 0:
            conn[ptDir][(i, j)] = res
    rooms[name] = tuple(rec)
    conns[name] = conn

tileSide = 1
for _ in range(8 + 1):
    tileSide *= n
    newConns = dict()
    pts = [(i, j) for i in range(n) for j in range(m)]
    for name, room in rooms.items():
        openings = set()
        for j in range(m):
            for coor in conns[room[0][j]][(-1, 0)]:
                openings.add(((0, j), coor, (-1, 0)))
            for coor in conns[room[n - 1][j]][(1, 0)]:
                openings.add(((n - 1, j), coor, (1, 0)))
        for i in range(n):
            for coor in conns[room[i][0]][(0, -1)]:
                openings.add(((i, 0), coor, (0, -1)))
            for coor in conns[room[i][m - 1]][(0, 1)]:
                openings.add(((i, m - 1), coor, (0, 1)))
        conn = dict()
        for coor, tileCoor, ptDir in openings:
            if ptDir not in conn:
                conn[ptDir] = dict()
            h = [(0, coor, tileCoor, ptDir)]
            dist = dict()
            while len(h) != 0:
                d, ccoor, ttileCoor, pptDir = hq.heappop(h)
                if (ccoor, ttileCoor, pptDir) in dist:
                    continue
                dist[(ccoor, ttileCoor, pptDir)] = d
                for newTileCoor, newPtDir, step in (
                    conns[room[ccoor[0]][ccoor[1]]]
                    .get(pptDir, dict())
                    .get(ttileCoor, tuple())
                ):
                    if (ccoor, newTileCoor, newPtDir) not in dist:
                        hq.heappush(h, (d + step, ccoor, newTileCoor, newPtDir))
                i, j = ccoor
                ti, tj = ttileCoor
                di, dj = pptDir
                newI, newJ = i + di, j + dj
                newTi, newTj = (
                    (ti + di + tileSide) % tileSide,
                    (tj + dj + tileSide) % tileSide,
                )
                if (
                    0 <= newI < n
                    and 0 <= newJ < m
                    and (newTi, newTj) in conns[room[newI][newJ]][(-di, -dj)]
                ):
                    hq.heappush(h, (d + 1, (newI, newJ), (newTi, newTj), (-di, -dj)))
            res = tuple(
                (
                    (
                        otherCoor[0] * tileSide + otherTileCoor[0],
                        otherCoor[1] * tileSide + otherTileCoor[1],
                    ),
                    otherPtDir,
                    step,
                )
                for (otherCoor, otherTileCoor, otherPtDir), step in dist.items()
                if (otherCoor, otherTileCoor, otherPtDir) != (coor, tileCoor, ptDir)
                and (otherCoor, otherTileCoor, otherPtDir) in openings
            )
            if len(res) != 0:
                conn[ptDir][
                    (coor[0] * tileSide + tileCoor[0], coor[1] * tileSide + tileCoor[1])
                ] = res
        newConns[name] = conn
    conns = newConns

print(
    min(
        entry[-1]
        for k, v in conns["T"][(0, -1)].items()
        for entry in v
        if entry[1] == (0, 1)
    )
)

# part 2
# no part 2 :(
