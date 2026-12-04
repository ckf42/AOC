import AOCInit
import util

if __name__ != "__main__":
    exit()

inp = util.getInput(d=4, y=2026)

codes = inp.splitlines()
colors = "roygbv"


# part 1
def complen(barcode):
    l = len(barcode)
    for testlen in range(1, l):
        choices = [set(colors) for _ in range(testlen)]
        fail = False
        for i, c in enumerate(barcode):
            idx = i % testlen
            if len(choices[idx]) == 0 or (c != "?" and c not in choices[idx]):
                fail = True
                break
            if c != "?":
                choices[idx] = set((c,))
        if not fail:
            return testlen
    return l


print(sum(complen(code) for code in codes))


# part 2
print(complen("".join(codes)))
