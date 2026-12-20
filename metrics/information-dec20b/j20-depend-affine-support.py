"""Exact controls for affine-support fields and repeated translated moves."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log
from random import Random

edges = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 3)]
c = [1, -1, 1, -2, 1, -1, 1]
S = [tuple(int(v in e) for v in range(6)) + (b,) for b in range(2) for e in edges]
w = c + [-x for x in c]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def plus(a, b, sign=1):
    return tuple(x+sign*y for x, y in zip(a, b, strict=True))


def rank(rows):
    piv = {}
    for row in rows:
        r = list(map(F, row))
        for i, s in piv.items():
            t = r[i]
            r = [a-t*b for a, b in zip(r, s)]
        if any(r):
            j = next(i for i, t in enumerate(r) if t)
            piv[j] = [t/r[j] for t in r]
    return len(piv)


def phi(s):
    return (1,) + s + tuple(x*y for x, y in combinations(s, 2))


def geometry():
    for x in product(range(2), repeat=7):
        penalty = (sum(x[:6])-2)**2 + sum(x[i]*x[j] for i, j in combinations(range(6), 2)
                                         if (i, j) not in edges and (j, i) not in edges)
        assert (penalty == 0) == (x in S)
    assert rank([(1,)+s for s in S]) == 7
    assert rank([phi(s) for s in S]) == 13
    assert all(dot(w, r) == 0 for r in zip(*(phi(s) for s in S)))
    pairs = {}
    rectangles = []
    for i, j in combinations(range(14), 2):
        key = plus(S[i], S[j])
        for a, b in pairs.get(key, []):
            r = [int(k in (i, j))-int(k in (a, b)) for k in range(14)]
            assert all(r[v]+r[v+7] == 0 for v in range(7))
            rectangles.append(r)
        pairs.setdefault(key, []).append((i, j))
    assert rank(rectangles) == 6
    # Kernel basis: lifted graph circulation and six changes of bit allocation.
    basis = [c+[0]*7]
    for j in range(1, 7):
        r = [0]*14
        r[0] = r[j+7] = 1
        r[7] = r[j] = -1
        basis.append(r)
    for j, r in enumerate(basis):
        assert sum(r) == 0 and all(dot(r, t) == 0 for t in zip(*S))
        assert [r[0]+r[7]] + r[8:] == [int(i == j) for i in range(7)]
    print("128 exposures, ranks 7 and 13, rectangles and rank", len(rectangles), rank(rectangles))


def partition(v):
    # Two remaining completions. The negative squared term is evaluated
    # at a translated additive state. An arbitrary common scale cancels.
    return F(2)**(-sum(x*x for x in v)) + 3*F(2)**(-sum((x-1)**2 for x in v))


def loops():
    rng = Random(317)
    left = [j for j, a in enumerate(w) for _ in range(a)]
    right = [j for j, a in enumerate(w) for _ in range(-a)]
    assert len(left) == len(right) == 8
    different = 0
    for _ in range(128):
        rng.shuffle(left)
        rng.shuffle(right)
        factors = [rng.randint(-8, 8) for _ in phi(S[0])]
        fields = [dot(phi(s), factors) for s in S]
        # delta=1/3, reference weight 2^(3w), site log2 score h+w.
        out = [[rng.randint(-2, 2) for _ in range(7)] for _ in range(2)]
        d = [tuple(dot(row, s) for row in out) for s in S]
        start = tuple(rng.randint(-2, 2) for _ in range(2))
        z = start
        moved = fixed = F(1)
        for i, j in zip(left, right):
            at = plus(z, d[j], -1)
            weight = F(2)**(fields[i]+w[i]-fields[j]-w[j])
            moved *= weight*partition(plus(at, d[i]))/partition(plus(at, d[j]))
            fixed *= weight*partition(plus(start, d[i]))/partition(plus(start, d[j]))
            z = plus(at, d[i])
        assert z == start
        assert moved == 2**dot(w, w)
        assert moved**3 == 2**(3*dot(w, w))
        if out[0][6]+out[1][6] == 0:
            # After removing the common quadratic the remaining term
            # depends on the sum of the two output coordinates only.
            assert moved == fixed
        different += moved != fixed
    assert 0 < different < 128
    print("translated chains, different without translation", 128, different)


def reserve():
    v = [max(x, 0) for x in w]
    assert sum(v) == 8
    for k in (1, 2, 8, 64, 1024):
        m, n = 8*k**3, 14*k**4+8*k**3
        t = [k**4+k**3*a for a in v]
        assert sum(t) == n and all(t[i] >= (n-m)//14 for i in range(14))
        ratio = F(1)
        for x, a in zip(t, w):
            ratio *= F(x)**a
        assert ratio == F(k+1, k)**6 * F(k+2, k)**2
        scaled = log(float(ratio))*n/m
        print("k, contrast divided by pin fraction", k, scaled)
    assert abs(scaled-17.5) < .05


if __name__ == "__main__":
    geometry()
    loops()
    reserve()
