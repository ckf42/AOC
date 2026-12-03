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
    for j in range(l):
        if i == j:
            continue
        x2, y2 = nodes[j]
        dx, dy = y1 - y2, x2 - x1
        if (
            0 <= x1 + dx < n
            and 0 <= x2 + dx < n
            and 0 <= y1 + dy < m
            and 0 <= y2 + dy < m
            and graph[x1 + dx][y1 + dy] == "#"
            and graph[x2 + dx][y2 + dy] == "#"
        ):
            count += 1
print(count // 4)
