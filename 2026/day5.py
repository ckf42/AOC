import AOCInit
import util

if __name__ != '__main__':
    exit()

inp = util.getInput(d=5, y=2026)

btns = list()
for p in inp.split():
    tag = p[1:-1]
    if tag == 'bksp':
        btns.append(lambda x: x // 10)
    elif tag == 'oct':
        btns.append(lambda x: int(oct(x)[2:]))
    elif tag[0] == '*':
        btns.append(lambda x, v=int(tag[1:]): x * v)
    elif tag[0] == '/':
        btns.append(lambda x, v=int(tag[1:]): x // v)
    elif '->' in tag:
        a, b = tag.split('->')
        btns.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))
    else:
        v = int(tag)
        btns.append(lambda x, v=int(v): x * 10 + v)


# part 1
visited = set()
buff = set([0])
for _ in range(3):
    buff = set(
        m(x)
        for x in buff
        for m in btns
    ) - visited
    visited.update(buff)
print(sum(visited))

# part 2
btns = [
    lambda x, m=m: x if (mx := m(x)) >= 10000 else mx
    for m in btns
]
visited = set()
buff = set([0])
while len(buff) != 0:
    buff = set(
        m(x)
        for x in buff
        for m in btns
    ) - visited
    visited.update(buff)
print(sum(visited))

