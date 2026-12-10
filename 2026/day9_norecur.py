import AOCInit
import util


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


st = [(0, c) for c in getChoices(*blanks[0]) if not looping(*blanks[0], c)]
while len(st) != 0:
    idx, mark = st.pop()
    i, j = blanks[idx]
    grid[i][j] = mark
    if mark == ".":
        # search on i,j failed
        continue
    if idx == len(blanks) - 1:
        # marked last one
        break
    idx += 1
    i, j = blanks[idx]
    st.append((idx, "."))
    for c in getChoices(i, j):
        if idx != len(blanks) - 1 and looping(i, j, c):
            continue
        st.append((idx, c))

assert len(st) != 0

print(evalGrid(grid))
