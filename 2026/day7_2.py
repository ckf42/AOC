import AOCInit
import util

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
                    {a + "_x": Fraction(2), b + "_x": Fraction(-1), c + "_x": Fraction(-1), "const": Fraction(0)},
                    {a + "_y": Fraction(2), b + "_y": Fraction(-1), c + "_y": Fraction(-1), "const": Fraction(0)},
                ]
            )
        case _:
            print(line)
n = len(matrix)
variables = sorted(v for v in set().union(*(r.keys() for r in matrix)) if v != "const")

pivotRecord = []
for v in variables:
    if len(pivotRecord) == n:
        break
    for i in range(len(pivotRecord), n):
        if matrix[i].get(v, Fraction(0)) != 0:
            break
    else:
        continue
    pivotRecord.append(v)
    matrix[i], matrix[len(pivotRecord) - 1] = matrix[len(pivotRecord) - 1], matrix[i]
    pivotRow = matrix[len(pivotRecord) - 1]
    val = pivotRow[v]
    for k in pivotRow:
        pivotRow[k] /= val
    for i in range(len(pivotRecord), n):
        row = matrix[i]
        val = row.get(v, Fraction(0))
        if val == 0:
            continue
        for k, pval in pivotRow.items():
            row[k] = row.get(k, Fraction(0)) - val * pval
            if row[k] == 0:
                del row[k]

valDict = dict()
for pidx, pv in zip(range(len(pivotRecord) - 1, -1, -1), pivotRecord[::-1]):
    prow = matrix[pidx]
    for k in [kk for kk, vv in prow.items() if kk != "const" and vv == 0]:
        del prow[k]
    if len(prow) == 2:
        valDict[pv] = prow["const"]
    for i in range(pidx):
        row = matrix[i]
        val = row.get(pv, Fraction(0))
        if val == 0:
            continue
        for k, pval in prow.items():
            row[k] = row.get(k, Fraction(0)) - val * pval
            if row[k] == 0:
                del row[k]

# part 1
# assert all(f"SHOVEL_{suff}" in valDict and valDict[f"SHOVEL_{suff}"].is_integer() for suff in "xy")
print(",".join(str(valDict[f"SHOVEL_{suff}"]) for suff in "xy"))

# part 2
# assert all(f"X_{suff}" in valDict and valDict[f"X_{suff}"].is_integer() for suff in "xy")
print(",".join(str(valDict[f"X_{suff}"]) for suff in "xy"))
