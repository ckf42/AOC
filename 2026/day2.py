import AOCInit
import util

if __name__ != "__main__":
    exit()

inp = util.getInput(d=2, y=2026)

inp = inp.strip()

step = {c: i for i, c in enumerate("roygbv")}


def get_dist(x):
    idx = 0
    m = 0
    for c in x:
        mm = step[c]
        if mm > m:
            idx += mm - m
        else:
            idx += mm + 6 - m
        m = mm
    return idx


# part 1
print(get_dist(inp))

# part 2
print(get_dist("".join(sorted(inp, key=lambda c: (6 - step[c]) % 6))))
