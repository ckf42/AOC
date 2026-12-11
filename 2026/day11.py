import AOCInit
import util

if __name__ != "__main__":
    exit()


inp = util.getInput(d=11, y=2026)

inf = float("inf")


def cap(itv1, itv2):
    a, b = itv1
    c, d = itv2
    l = max(a, c)
    u = min(b, d)
    if l <= u:
        return (l, u)
    return (inf, -inf)


def shift(itv, offset, flip=False):
    if flip:
        return (-itv[1] + offset, -itv[0] + offset)
    return (itv[0] + offset, itv[1] + offset)


def valid(itv):
    return itv[0] <= itv[1]


inst = list()
revInst = list()
for line in inp.splitlines():
    match line.split():
        case ["acc", "=", "acc", "+", val]:
            v = int(val)
            inst.append(lambda x, v=v: x + v)
            revInst.append(lambda itvs, v=v: [(a - v, b - v) for (a, b) in itvs])
        case ["acc", "=", "acc", "+", val, "if", "acc", ">", cval]:
            v = int(val)
            c = int(cval)
            inst.append(lambda x, v=v, c=c: x + v if x > c else x)
            # (-inf, c] -> (-inf, c]
            # [c + 1, inf) -> [c + v + 1, inf)
            revInst.append(
                lambda itvs, v=v, c=c: [
                    preim
                    for itv in itvs
                    for preim in [shift(cap(itv, (c + v + 1, inf)), -v), cap(itv, (-inf, c))]
                    if valid(preim)
                ]
            )
        case ["acc", "=", "acc", "+", val, "if", "acc", "<", cval]:
            v = int(val)
            c = int(cval)
            inst.append(lambda x, v=v, c=c: x + v if x < c else x)
            # (-inf, c - 1] -> (-inf, c + v - 1]
            # [c, inf) -> [c, inf)
            revInst.append(
                lambda itvs, v=v, c=c: [
                    preim
                    for itv in itvs
                    for preim in [shift(cap(itv, (-inf, c + v - 1)), -v), cap(itv, (c, inf))]
                    if valid(preim)
                ]
            )
        case ["acc", "=", val, "-", "acc"]:
            v = int(val)
            inst.append(lambda x, v=v: v - x)
            revInst.append(lambda itvs, v=v: [(v - b, v - a) for (a, b) in itvs])
        case ["acc", "=", val, "-", "acc", "if", "acc", "<", cval]:
            v = int(val)
            c = int(cval)
            inst.append(lambda x, v=v, c=c: v - x if x < c else x)
            # (-inf, c - 1] -> [v - c + 1, inf)
            # [c, inf) -> [c, inf)
            revInst.append(
                lambda itvs, v=v, c=c: [
                    preim
                    for itv in itvs
                    for preim in [shift(cap(itv, (v - c + 1, inf)), v, flip=True), cap(itv, (c, inf))]
                    if valid(preim)
                ]
            )
        case ["acc", "=", val, "-", "acc", "if", "acc", ">", cval]:
            v = int(val)
            c = int(cval)
            inst.append(lambda x, v=v, c=c: v - x if x > c else x)
            # (-inf, c] -> (-inf, c]
            # [c + 1, inf) -> (-inf, v - c - 1]
            revInst.append(
                lambda itvs, v=v, c=c: [
                    preim
                    for itv in itvs
                    for preim in [shift(cap(itv, (-inf, v - c - 1)), v, flip=True), cap(itv, (-inf, c))]
                    if valid(preim)
                ]
            )

# part 1
acc = 2026
for cmd in inst:
    acc = cmd(acc)
print(acc)


# part 2
acc = [(2026, 2026)]
accList = []
for cmd in revInst[::-1]:
    for itv in sorted(cmd(acc)):
        while True:
            if len(accList) == 0 or accList[-1][1] + 1 < itv[0]:
                accList.append(itv)
                break
            else:
                a, b = accList.pop()
                itv = (a, max(b, itv[1]))
    acc, accList = accList, []
print(sum(b - a + 1 for a, b in acc))
