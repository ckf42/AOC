import AOCInit
import util

if __name__ != "__main__":
    exit()

inp = util.getInput(d=3, y=2026)

graph, n, m = util.asGrid(inp)
nodes = list()
for i in range(n):
    for j in range(m):
        if graph[i][j] == "#":
            nodes.append((i, j))
l = len(nodes)

# part 1
count = 0
for i in range(l):
    x1, y1 = nodes[i]
    for j in range(i + 1, l):
        x2, y2 = nodes[j]
        if not (x1 < x2 and y1 < y2 and x2 - x1 == y2 - y1):
            continue
        if graph[x1][y2] == "#" and graph[x2][y1] == "#":
            count += 1
print(count)


# part 2
count = 0
for i in range(l):
    x1, y1 = nodes[i]
    for j in range(i + 1, l):
        x2, y2 = nodes[j]
        dx, dy = x2 - x1, y2 - y1
        if not (dx >= 0 and dy > 0):
            continue
        sx, sy = x1 + x2, y1 + y2
        if (sx + dy) % 2 != 0:
            continue
        ax, ay = (sx + dy) // 2, (sy - dx) // 2
        bx, by = (sx - dy) // 2, (sy + dx) // 2
        if (
            0 <= ax < n
            and 0 <= bx < n
            and 0 <= ay < m
            and 0 <= by < m
            and graph[ax][ay] == "#"
            and graph[bx][by] == "#"
        ):
            count += 1
print(count)
