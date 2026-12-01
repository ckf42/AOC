import AOCInit
import util

if __name__ != '__main__':
    exit()

inp = util.getInput(d=1, y=2026)

vals = util.getInts(inp)
d = dict()
for v in vals:
    d[v] = d.get(v, 0) + 1
arr = sorted([(f, v) for v, f in d.items()])

# part 1
print(util.prod(v for f, v in arr[-3:]))

# part 2
print(util.prod(v for f, v in arr[:3]))

