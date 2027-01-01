"""Replay tilted boxes on two affine lines of singleton frequencies."""
from fractions import Fraction as F
from itertools import combinations, product

k = 6
bits = list(product((0, 1), repeat=k))
masks = [v for v in bits if sum(v) == 2]
pairs = [(i, j) for i in range(k) for j in range(i+1, k)]


def val(a, v, mode):
    h = sum(x*y for x, y in zip(a, v)) + mode
    return (h-1)*(h-2)//2


def box(p, w):
    bad = next((i for i, x in enumerate(p[w]) if x not in (0, 1)), None)

    def residual(a):
        z = a[0]
        return [F(x) - ((1-z)*y+z*t) for x, y, t in zip(a, p[0], p[1])]

    def hamming(a):
        d = residual(a)
        r = sum((1-2*x)*y for x, y in zip(p[w], d))
        return [2*k*k*(y+(2*x-1)*r/(2*k)) for x, y in zip(p[w], d)]

    def tilted(a, b):
        d = residual(a)
        u = d[bad] / (b-p[w][bad])
        return [2*k*k*(y+(x-F(1, 2))*u) for x, y in zip(p[w], d)]

    if bad is None:
        return [hamming], (lambda _a: 0)
    return [lambda a: tilted(a, 0), lambda a: tilted(a, 1)], (lambda a: a[bad])


def replay(p0, p1):
    p = [tuple(map(F, x)) for x in (p0, p1)]
    tests = cases = free = 0
    families = [box(p, w) for w in (0, 1)]
    for fns, _ in families:
        for fn in fns:
            for a in p:
                assert fn(a) == [0]*k
    for a in masks:
        auc = a[0]
        fns, index = families[auc]
        if a == p[auc]:
            free += 1
            continue
        costs = fns[index(a)](a)
        assert all(c >= k if x else c <= -k for c, x in zip(costs, a))
        for y in bits:
            loss = sum(max(0, c)-c*u for c, u in zip(costs, y))
            diff = [x-u for x, u in zip(a, y)]
            assert loss >= k*sum(map(abs, diff))
            for weight in (F(0), F(2, 7), F(1)):
                for other, _ in families:
                    for g in other:
                        z = [(1-weight)*x + weight*t for x, t in zip(p[0], a)]
                        assert g(z) == [weight*x for x in g(a)]
            cases += 1
            for v in bits:
                pair = 0
                for i, j in pairs:
                    x = abs(diff[i]) + diff[i]*a[j]*v[i]*v[j]
                    z = abs(diff[j]) + diff[j]*y[i]*v[i]*v[j]
                    assert x >= 0 and z >= 0
                    pair += x+z
                for mode in (0, 1, 2):
                    single = [abs(d)+d*(mode-1)*b for d, b in zip(diff, v)]
                    assert min(single) >= 0
                    left = val(a, v, mode)+k*sum(map(abs, diff))
                    assert left == val(y, v, mode)+pair+sum(single)
                    tests += 1
    print("exceptional", free, "active block cases", cases, "loss identities", tests)


def failures(r):
    # The anchor is the filler bank. Only its first label is a pin.
    F0 = set(range(2*r, 3*r))
    pin = 2*r
    balanced = triples = 0
    for z in product((0, 1), repeat=r):
        a = {2*i+x for i, x in enumerate(z)}
        b = set(range(2*r)) - a
        for part in combinations(range(r), 3):
            for x, y in product((0, 1), repeat=2):
                word = {pin, 2*part[0], 2*part[1]+x, 2*part[2]+y}
                assert len(F0 & word) == 1
                h = len(a & word)
                assert len(b & word) == 3-h
                assert (h-1)*(h-2)//2 == int(h in (0, 3))
                triples += 1
        for l in range(1, r+1):
            padding = {pin+1+i for i in range(r-l)}
            main = {j for j in a if j < 2*l} | padding
            other = [({2*i+1-z[i]} | (F0-{3*r-1})) for i in range(l)]
            rows = [main]+other
            assert all(len(row) == r for row in rows)
            assert all(sum(i in row for row in rows) == 1 for i in range(2*l))
            for test in product((0, 1), repeat=l):
                word = {pin} | {2*i+1 for i in range(l) if test[i]}
                assert len(F0 & word) == 1
                assert all(1 <= len(row & word) <= 2 for row in other)
                assert len(main & word) == sum(xx*zz for xx, zz in zip(test, z))
                balanced += 1
    print("triple tests", triples, "balanced tests", balanced)


if __name__ == "__main__":
    replay((0, 0, F(1, 2), F(1, 2), F(1, 2), F(1, 2)), (1, 1, 0, 0, 0, 0))
    replay((0, 0, 1, 1, 0, 0), (1, 2, -1, 0, 0, 0))
    failures(6)
