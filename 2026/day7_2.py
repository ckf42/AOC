import AOCInit
import util

from collections import defaultdict

# from fractions import Fraction
Fraction = int


if __name__ != "__main__":
    exit()


inp = util.getInput(d=7, y=2026)

matrix = []
for line in inp.splitlines():
    match line.split():
        case [a, "is", "at", coor]:
            ox, oy = map(Fraction, coor.split(","))
            matrix.extend(
                [
                    {a + "_x": Fraction(1), "const": ox},
                    {a + "_y": Fraction(1), "const": oy},
                ]
            )
        case [a, "is", coor, "from", b]:
            ox, oy = map(Fraction, coor.split(","))
            matrix.extend(
                [
                    {a + "_x": Fraction(1), b + "_x": Fraction(-1), "const": ox},
                    {a + "_y": Fraction(1), b + "_y": Fraction(-1), "const": oy},
                ]
            )
        case [a, "is", "between", b, "and", c]:
            matrix.extend(
                [
                    {
                        a + "_x": Fraction(2),
                        b + "_x": Fraction(-1),
                        c + "_x": Fraction(-1),
                        "const": Fraction(0),
                    },
                    {
                        a + "_y": Fraction(2),
                        b + "_y": Fraction(-1),
                        c + "_y": Fraction(-1),
                        "const": Fraction(0),
                    },
                ]
            )
        case _:
            print(line)
n = len(matrix)
variables = sorted(v for v in set().union(*(r.keys() for r in matrix)) if v != "const")

presence = defaultdict(list)

pivotRecord = []
for v in variables:
    if len(pivotRecord) == n:
        break
    l = len(pivotRecord)
    for i in range(l, n):
        if matrix[i].get(v, Fraction(0)) != 0:
            break
    else:
        continue
    pivotRecord.append(v)
    matrix[i], matrix[l] = matrix[l], matrix[i]
    pivotRow = matrix[l]
    val = pivotRow[v]
    for k in pivotRow:
        presence[k].append(l)
        pivotRow[k] /= val
    presence[v].pop()
    for i in range(len(pivotRecord), n):
        row = matrix[i]
        val = row.get(v, Fraction(0))
        if val == 0:
            continue
        for k, pval in pivotRow.items():
            row[k] = row.get(k, Fraction(0)) - val * pval
            if row[k] == 0:
                del row[k]
for i in range(len(pivotRecord), n):
    r = matrix[i]
    for k in list(r.keys()):
        if r[k] == 0:
            del r[k]
        else:
            presence[k].append(i)
del presence['const']

valDict = dict()
for pidx in range(len(pivotRecord) - 1, -1, -1):
    pv = pivotRecord[pidx]
    prow = matrix[pidx]
    for k in [kk for kk, vv in prow.items() if kk != "const" and vv == 0]:
        del prow[k]
    if len(prow) == 2:
        valDict[pv] = prow["const"]
    for i in presence[pv]:
        row = matrix[i]
        val = row.get(pv, Fraction(0))
        for k, pval in prow.items():
            row[k] = row.get(k, Fraction(0)) - val * pval
            if row[k] == 0:
                del row[k]

# part 1
# assert all(f"SHOVEL_{suff}" in valDict and valDict[f"SHOVEL_{suff}"].is_integer() for suff in "xy")
print(",".join(str(int(valDict[f"SHOVEL_{suff}"])) for suff in "xy"))

# part 2
# assert all(f"X_{suff}" in valDict and valDict[f"X_{suff}"].is_integer() for suff in "xy")
print(",".join(str(int(valDict[f"X_{suff}"])) for suff in "xy"))
