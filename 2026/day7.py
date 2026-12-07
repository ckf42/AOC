import AOCInit
import util

from collections import defaultdict

import z3

if __name__ != "__main__":
    exit()

inp = util.getInput(d=7, y=2026)

# part 1
inst = dict()

edges = defaultdict(list)


for line in inp.splitlines():
    parts = line.split()
    if (parts[1], parts[2]) == ("is", "at"):
        v = tuple(util.getInts(parts[3]))
        inst[parts[0]] = lambda v=v: v
    elif parts[-2] == "from":
        v = util.getInts(parts[2])
        r = parts[-1]
        inst[parts[0]] = lambda v=v, r=r: tuple(a + b for a, b in zip(inst.get(r)(), v))
        edges[parts[0]].append(r)
        edges[r].append(parts[0])
    elif parts[2] == "between":
        r1 = parts[3]
        r2 = parts[5]
        inst[parts[0]] = lambda r1=r1, r2=r2: tuple((a + b) // 2 for a, b in zip(inst.get(r1)(), inst.get(r2)()))
        vs = (parts[0], r1, r2)
        for i in range(3):
            edges[vs[i]].extend((v for j, v in enumerate(vs) if j != i))
print(",".join(map(str, inst.get("SHOVEL")())))

# part 2
# print(",".join(map(str, inst.get("X")())))

solver = z3.Solver()

visited = set()
b = ["X"]
while len(b) != 0:
    x = b.pop()
    if x in visited:
        continue
    visited.add(x)
    for nb in edges[x]:
        b.append(nb)

variables = dict()


def get(name):
    if name not in variables:
        variables[name] = z3.Real(name=name)
    return variables[name]


for line in inp.splitlines():
    parts = line.split()
    if parts[0] not in visited:
        continue
    if (parts[1], parts[2]) == ("is", "at"):
        vx, vy = tuple(util.getInts(parts[3]))
        solver.add(get(parts[0] + "_x") == vx)
        solver.add(get(parts[0] + "_y") == vy)
    elif parts[-2] == "from":
        ox, oy = tuple(util.getInts(parts[2]))
        solver.add(get(parts[0] + "_x") == get(parts[-1] + "_x") + ox)
        solver.add(get(parts[0] + "_y") == get(parts[-1] + "_y") + oy)
    elif parts[2] == "between":
        r1 = parts[-3]
        r2 = parts[-1]
        solver.add(get(parts[0] + "_x") * 2 == get(r1 + "_x") + get(r2 + "_x"))
        solver.add(get(parts[0] + "_y") * 2 == get(r1 + "_y") + get(r2 + "_y"))
print(solver.check())
model = solver.model()
print(",".join(map(str, (model.evaluate(get("X_x")), model.evaluate(get("X_y"))))))
