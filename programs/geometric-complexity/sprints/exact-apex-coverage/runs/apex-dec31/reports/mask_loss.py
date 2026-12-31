"""Exact local checks of the seven-comparison replacement and row count."""
from itertools import combinations, product

ZERO = (0, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return add(x, y[::-1])


def val(x):
    return x[0] - x[1]


def high(x, y, slots):
    a, b = x[0] + y[1], y[0] + x[1]
    top = max(a, b)
    slots.extend((top - a, top - b))
    z = (top, x[1] + y[1])
    assert val(z) == max(val(x), val(y))
    return z


def branch(d, u, slots):
    return high(high(add(d, u), ZERO, slots), high(sub(d, u), ZERO, slots), slots)


def replacement(x, y, u, v):
    assert val(u) * val(v) == 0
    slots = []
    d = sub(x, y)
    a, b = branch(d, u, slots), branch(d, v, slots)
    z = add(y, high(a[::-1], b[::-1], slots)[::-1])
    assert val(z) == max(val(x), val(y))
    assert len(slots) == 14 and min(slots) == 0
    return z, slots


def clip(x, m):
    return max(-m, min(x, m))


def shifts(t, p, q):
    s = t - 2*q
    return clip(s, max(t-2*p, 0)), clip(s, max(2*p-t, 0))


def mask(row, axes):
    out = 0
    for i, x in enumerate(row):
        if (axes >> i) & 1:
            out = abs(out-x)
    return out


def check():
    count = 0
    for x, y in product(range(-6, 7), repeat=2):
        for t in range(7):
            for p, q in product(range(t+1), repeat=2):
                u, v = shifts(t, p, q)
                a, _ = replacement((x+9, 9), (y-7, -7), (u, 0), (v+3, 3))
                # A shared result and repeated input in the next two blocks.
                b, _ = replacement(add(a, a), (x, y), (v, 0), (u, 0))
                replacement(b, a, (u, 0), (v, 0))
                count += 3
    print('signed blocks', count)

    colors = [shifts(64, p, q) for p, q in product((0, 64), repeat=2)]
    values = range(-16, 17)
    best = []
    for u, v in colors:
        # The original gap can vary independently between colors.
        samples = [replacement((d, 0), ZERO, (u, 0), (v, 0))[1] for d in values]
        best.append([min(col) for col in zip(*samples)])
    assert min(max(col) for col in zip(*best)) >= 48
    print('slots tested in all four colors', len(best[0]))

    # Five pairs of forms. Any two give all sixteen outcomes equally often.
    pairs = [(1, 2), (4, 8), (16, 32), (64, 128), (85, 170)]
    records = []
    for row in product((0, 1), repeat=8):
        records.append(tuple(2*mask(row, a)+mask(row, b) for a, b in pairs))
    tests = 0
    for i, j in combinations(range(len(pairs)), 2):
        for a, b in product(range(4), repeat=2):
            assert sum(r[i] == a and r[j] == b for r in records) == 16
            assert sum(r[i] != a and r[j] != b for r in records) == 144
            tests += 1
    print('joint color and omission counts', tests)

    # Every 4-subset X has 36 marks. At these small parameters count
    # directly how many avoid a prescribed color at each of two gates.
    words = [w for w in product((0, 1), repeat=8) if sum(w) == 4]
    base = list(product((0, 1), repeat=8))
    cases = largest = 0
    for x in words:
        marked = [z for z, w in enumerate(base)
                  if sum(w) == 4 and sum(a*b for a, b in zip(x, w)) == 2]
        assert len(marked) == 36
        for i, j in combinations(range(len(pairs)), 2):
            tab = {}
            for z in marked:
                key = records[z][i], records[z][j]
                tab[key] = tab.get(key, 0) + 1
            for a, b in product(range(4), repeat=2):
                h = sum(v for (c, d), v in tab.items() if a != c and b != d)
                assert h == sum(records[z][i] != a and records[z][j] != b for z in marked)
                largest = max(largest, h)
                cases += 1
    assert largest == 30
    print('marked row checks', cases, 'largest omission set', largest)


if __name__ == '__main__':
    check()
