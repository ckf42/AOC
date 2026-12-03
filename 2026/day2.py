import AOCInit
import util

if __name__ != "__main__":
    exit()

inp = util.getInput(d=2, y=2026)

inp = inp.strip()

step = {c: i for i, c in enumerate("roygbv")}


contains = [False] * 6
contains[step["r"]] = True
idx = 0
m = 0
for c in inp:
    contains[step[c]] = True
    mm = step[c]
    if mm > m:
        idx += mm - m
    else:
        idx += mm + 6 - m
    m = mm
# part 1
print(idx)

# part 2
res = len(inp) * 6
prev = 6
for i in range(5, 0, -1):
    if contains[i]:
        res -= prev - i
        prev = i
print(res)
