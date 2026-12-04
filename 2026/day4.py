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
        fail = False
        for i in range(testlen):
            choice = '?'
            for c in barcode[i::testlen]:
                if c == '?':
                    continue
                if choice == '?':
                    choice = c
                elif choice != c:
                    fail = True
                    break
            if fail:
                break
        if not fail:
            return testlen
    return l


print(sum(complen(code) for code in codes))


# part 2
print(complen("".join(codes)))
