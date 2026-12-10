import AOCInit
import util

import sys

sys.setrecursionlimit(2000)

if __name__ != "__main__":
    exit()

# inp = """\
# ...#..
# ......
# F...F.
# L..7..
# ......
# ...#..
# """

# inp = """\
# ..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# ..........
# """

inp = util.getInput(d=9, y=2026)

baseVal = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

deltas = {
    "|": ((1, 0), (-1, 0)),
    "-": ((0, 1), (0, -1)),
    "F": ((1, 0), (0, 1)),
    "7": ((1, 0), (0, -1)),
    "L": ((-1, 0), (0, 1)),
    "J": ((-1, 0), (0, -1)),
}


grid, n, m = util.asGrid(inp)
for i in range(n):
    grid[i] = list(grid[i])


def getChoices(i, j):
    choices = set(baseVal.keys())
    if i == 0 or grid[i - 1][j] in "#-LJ":
        choices.difference_update("|LJ")
    if i != 0 and grid[i - 1][j] in "|F7":
        choices.intersection_update("|LJ")
    if i == n - 1 or grid[i + 1][j] in "#-F7":
        choices.difference_update("|F7")
    if i != n - 1 and grid[i + 1][j] in "|LJ":
        choices.intersection_update("|F7")
    if j == 0 or grid[i][j - 1] in "#|7J":
        choices.difference_update("-7J")
    if j != 0 and grid[i][j - 1] in "-FL":
        choices.intersection_update("-7J")
    if j == m - 1 or grid[i][j + 1] in "#|FL":
        choices.difference_update("-FL")
    if j != m - 1 and grid[i][j + 1] in "-7J":
        choices.intersection_update("-FL")
    return choices


def evalGrid(g):
    return sum(baseVal.get(g[i][j], 0) * (1 + i + 1000 * j) for i in range(n) for j in range(m))


# part 1
blanks = [(i, j) for i in range(n) for j in range(m) if grid[i][j] == "."]

updated = True
while updated:
    updated = False
    for i, j in blanks:
        if grid[i][j] != ".":
            continue
        choices = getChoices(i, j)
        if len(choices) == 1:
            grid[i][j] = next(iter(choices))
            updated = True


print(evalGrid(grid))


# part 2
blanks = [(i, j) for i in range(n) for j in range(m) if grid[i][j] == "."]


def looping(i, j, c):
    a, b = [(i + di, j + dj) for di, dj in deltas[c]]
    pa = (i, j)
    while a != b and (ca := grid[a[0]][a[1]]) != ".":
        na = [aa for di, dj in deltas[ca] if (aa := (a[0] + di, a[1] + dj)) != pa][0]
        a, pa = na, a
    return a == b


def isLastBlank(idx):
    return all(grid[i][j] != "." for i, j in blanks[idx + 1 :])


def printGrid():
    for r in grid:
        print("".join(r))


def backtrack(idx):
    if idx == len(blanks):
        return True
    i, j = blanks[idx]
    for c in getChoices(i, j):
        if not isLastBlank(idx) and looping(i, j, c):
            continue
        edits = [(i, j)]
        grid[i][j] = c
        updated = True
        failed = False
        while updated and not failed:
            updated = False
            for iidx in range(idx + 1, len(blanks)):
                ii, jj = blanks[iidx]
                if grid[ii][jj] != ".":
                    continue
                choices = [cc for cc in getChoices(ii, jj) if isLastBlank(iidx) or not looping(ii, jj, cc)]
                if len(choices) == 1:
                    grid[ii][jj] = choices[0]
                    edits.append((ii, jj))
                    updated = True
                elif len(choices) == 0:
                    failed = True
                    break
        if not failed and backtrack(idx + 1):
            return True
        for x, y in edits:
            grid[x][y] = "."
    return False


assert backtrack(0)
print(evalGrid(grid))
