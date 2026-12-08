import AOCInit
import util

import math

if __name__ != "__main__":
    exit()


inp = util.getInput(d=8, y=2026)

lines = inp.splitlines()

seed = lines[0].split(maxsplit=1)[1]
start = util.getInts(lines[1])[0] - 1  # 0-index
l = util.getInts(lines[2])[0]
n = len(seed)


def find(idx):
    while idx >= n:
        # n + i * (i + 1) / 2 > idx
        # => i > (-1 + sqrt(1 + 8 (idx - n))) / 2
        root = (math.sqrt(1 + 8 * (idx - n)) - 1) / 2
        i = math.ceil(root)
        if root == i:
            i += 1
        offset = n + i * (i + 1) // 2 - 1 - idx
        idx = i - 1 + offset
    return seed[idx]


# part 1
print("".join(find(i) for i in range(start, start + l)))


# part 2
start += 100000000000000
print("".join(find(i) for i in range(start, start + l)))
