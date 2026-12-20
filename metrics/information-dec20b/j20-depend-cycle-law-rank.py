"""Stress the fixed-rank six-cycle split and its distinct information channel."""
from fractions import Fraction as F
from itertools import product
from math import log
from random import Random


def contract():
    count = 0
    for size in (3, 6):
        for weights in product((1, 3), repeat=size):
            p = [a/sum(weights) for a in weights]
            for qraw in product((0, 1, 2), repeat=size):
                if not sum(qraw):
                    continue
                r = [v/sum(qraw)/a for v, a in zip(qraw, p)]
                def entropy(t):
                    return t*log(t) if t else 0.
                d = sum(a*entropy(x) for a, x in zip(p, r))
                e = sum(a*b*entropy((x+y)/2) for a, x in zip(p, r)
                        for b, y in zip(p, r))
                assert e <= (1-min(p)/4)*d+1e-13
                count += 1
    return count


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def pivot(rows):
    if not rows:
        return True
    a, *rest = sorted(rows, key=lambda row: max(map(abs, row)), reverse=True)
    j = max(range(len(a)), key=lambda i: abs(a[i]))
    if abs(a[j]) <= F(1, 2):
        return False
    assert all(abs(b[j]) <= abs(a[j]) for b in rest)
    projected = [tuple(b[i]-F(b[j], a[j])*a[i] for i in range(len(a)) if i != j)
                 for b in rest]
    return pivot(projected)


def inverse_test(rng):
    count = 0
    for d in range(1, 7):
        for _ in range(1400):
            rows = [tuple(rng.randrange(-99, 100)*10**rng.randrange(6) for _ in range(d))
                    for _ in range(d)]
            if not pivot(rows):
                continue
            x = [rng.randrange(-5000, 5001) for _ in range(d)]
            m = max(abs(dot(row, x)) for row in rows)
            assert sum(map(abs, x)) <= 2*(4**d-1)//3*m
            count += 1
    return count


def masks(rng):
    tests = nonzero = 0
    for n in (6, 12):
        # Equal margins. Distinct letter codes use a position-dependent affine map.
        letters = [(r, (r+k) % 3) for k in range(2) for r in range(3)]
        def base():
            a = [i for i in range(6) for _ in range(n//6)]
            rng.shuffle(a)
            return a
        for _ in range(1250):
            x = base()
            a, b = rng.sample(range(n), 2)
            if x[a] == x[b]:
                continue
            def swap(z):
                out = z.copy()
                out[a], out[b] = z[b], z[a]
                return out
            xp = swap(x)
            def aux():
                z = xp.copy()
                js = [j for j in range(n) if j not in (a, b)]
                js2 = rng.sample(js, len(js))
                for i, j in zip(js, js2):
                    z[i] = xp[j]
                return z
            d = 2
            h = [[rng.randrange(-8, 9) for _ in range(6)] for _ in range(n)]
            w = [[[rng.randrange(-8, 9) for _ in range(6)] for _ in range(n)]
                 for _ in range(d)]
            def image(z):
                return tuple(sum(row[r]+row[3+c]
                                 for row, (r, c) in zip(matrix, (letters[t] for t in z)))
                             for matrix in w)
            J = [[10**70, 21], [21, -10**48]]
            def apply(y):
                return tuple(dot(row, y) for row in J)
            def score(z):
                y = image(z)
                return 2*sum(h[j][t] for j, t in enumerate(z))+dot(y, apply(y))
            diff = sub(image(x), image(xp))
            rows = []
            for _ in range(d):
                u, v = aux(), aux()
                for y in (u, v):
                    assert all(sorted(p) == sorted(q)
                               for p, q in zip(zip(x, y), zip(xp, swap(y))))
                row = sub(image(u), image(v))
                rows.append(row)
                assert row == sub(image(swap(u)), image(swap(v)))
                val = score(u)-score(v)-score(swap(u))+score(swap(v))
                assert val == -2*dot(row, apply(diff))
                tests += 1
                nonzero += val != 0
            if pivot(rows):
                scale = max(abs(dot(row, apply(diff))) for row in rows)
                assert sum(map(abs, apply(diff))) <= 10*scale
    return tests, nonzero


if __name__ == "__main__":
    gen = Random(419200)
    print("conditional contraction", contract())
    print("pivot tests", inverse_test(gen))
    print("polarizations, nonzero", masks(gen))
