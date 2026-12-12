import AOCInit
import util

from collections import deque
import heapq as hq

if __name__ != "__main__":
    exit()


inp = util.getInput(d=12, y=2026)


# part 1
rooms = dict()
conns = dict()  # tag -> ptDir -> tileCoor -> tuple[nextTileCoor, newPtDir, dist]
n, m = 0, 0
for part in inp.split("\n" * 3):
    sects = part.split("\n" * 2)
    name = sects[0].split(" ", maxsplit=1)[1][1]
    rec, nr, mr = util.asGrid(sects[1])
    mund, nm, mm = util.asGrid(sects[2])
    if n == 0:
        n, m = nr, mr
    assert n == nr and m == mr
    assert n == nm and m == mm
    # assert n == m
    openings = set(
        [((0, j), (-1, 0)) for j in range(m) if mund[0][j] == "."]
        + [((n - 1, j), (1, 0)) for j in range(m) if mund[n - 1][j] == "."]
        + [((i, 0), (0, -1)) for i in range(n) if mund[i][0] == "."]
        + [((i, m - 1), (0, 1)) for i in range(n) if mund[i][m - 1] == "."]
    )
    conn = dict()
    for coor, ptDir in openings:
        q = deque([coor])
        dist = dict()
        d = 0
        while (s := len(q)) != 0:
            for _ in range(s):
                x, y = q.popleft()
                if (x, y) in dist:
                    continue
                dist[(x, y)] = d
                for dx, dy in util.integerLattice(2, 1):
                    xx, yy = x + dx, y + dy
                    if (
                        (xx, yy) not in dist
                        and 0 <= xx < n
                        and 0 <= yy < m
                        and mund[xx][yy] == "."
                    ):
                        q.append((xx, yy))
            d += 1
        if ptDir not in conn:
            conn[ptDir] = dict()
        res = tuple((p, d, dist[p]) for p, d in openings if p != coor and p in dist)
        if len(res) != 0:
            conn[ptDir][coor] = res
    rooms[name] = tuple(rec)
    conns[name] = conn


tileN = 1
tileM = 1
for _ in range(8 + 1):
    tileN *= n
    tileM *= m
    newConns = dict()
    for name, room in rooms.items():
        openings = set(
            [
                ((0, j), coor, (-1, 0))
                for j in range(m)
                for coor in conns[room[0][j]][(-1, 0)]
            ]
            + [
                ((n - 1, j), coor, (1, 0))
                for j in range(m)
                for coor in conns[room[n - 1][j]][(1, 0)]
            ]
            + [
                ((i, 0), coor, (0, -1))
                for i in range(n)
                for coor in conns[room[i][0]][(0, -1)]
            ]
            + [
                ((i, m - 1), coor, (0, 1))
                for i in range(n)
                for coor in conns[room[i][m - 1]][(0, 1)]
            ]
        )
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
                    (ti + di + tileN) % tileN,
                    (tj + dj + tileM) % tileM,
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
                        otherCoor[0] * tileN + otherTileCoor[0],
                        otherCoor[1] * tileM + otherTileCoor[1],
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
                    (coor[0] * tileN + tileCoor[0], coor[1] * tileM + tileCoor[1])
                ] = res
        newConns[name] = conn
    conns = newConns

print(
    min(
        step
        for _, v in conns["T"][(0, -1)].items()
        for _, otherPtDir, step in v
        if otherPtDir == (0, 1)
    )
)

# part 2
# no part 2 :(
