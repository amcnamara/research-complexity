"""Exact checks of the one-cycle and common-involution formulas."""
from itertools import product
from math import prod


def determinant(a):
    # Fraction-free elimination. All leading principal minors of I+qA
    # here are 1 mod |q|, so a zero pivot is an error.
    a = [row[:] for row in a]
    prev = 1
    for k in range(len(a)-1):
        pivot = a[k][k]
        assert pivot != 0
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                num = pivot*a[i][j] - a[i][k]*a[k][j]
                a[i][j], rem = divmod(num, prev)
                assert rem == 0
        prev = pivot
    return a[-1][-1]


def filled(d, q, terms):
    a = [[int(i == j) for j in range(d)] for i in range(d)]
    for w, p in terms:
        for i, j in enumerate(p):
            a[i][i] += 2*w*q
            a[i][j] -= w*q
            a[j][i] -= w*q
    return a


def determinants(q, n):
    # Power sums of s^2 and t^2, whose sum is 1+2q and product is q^2.
    sums = [2, 1+2*q]
    for _ in range(2, n+1):
        sums.append((1+2*q)*sums[-1] - q*q*sums[-2])
    return [v - 2*q**m for m, v in enumerate(sums)]


def partitions(n, start=1):
    if n == 0:
        yield ()
    for v in range(start, n+1):
        for rest in partitions(n-v, v):
            yield (v,) + rest


def cycles():
    parts = list(partitions(32))
    slopes = (9, 11, 15, 17, 23, 26, 30, 31, 53, 59, 80, 95, 101, 210)
    checked = 0
    for q in slopes:
        d = determinants(q, 32)
        assert d[1:7] == [1, 4*q+1, (3*q+1)**2, (4*q+1)*(2*q+1)**2,
                          (5*q*q+5*q+1)**2, (4*q+1)*(3*q+1)**2*(q+1)**2]
        if q == 30:
            assert all(d[i] == (6**i - 5**i)**2 for i in range(1, 33))
        for sign in (+1, -1):
            values = determinants(sign*q, 20)
            for m in range(1, 21):
                p = [(i+1) % m for i in range(m)]
                assert determinant(filled(m, q, [(sign, p)])) == values[m]
                checked += 1
        assert len({prod(d[m] for m in part) for part in parts}) == len(parts)
    # All smaller degrees are included by padding with fixed points.
    bad = determinants(2, 7)
    assert bad[1]*bad[6] == bad[2]**2*bad[3]
    print(f"signed determinants={checked} partitions={len(parts)} slopes={len(slopes)} "
          f"q=2 collision={bad[6]}")


def sparse():
    q = 30
    m = (1, 0, 3, 2, 4)
    identity = tuple(range(5))
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 3)]
    degree = [sum(i in e for e in edges) for i in range(6)]
    weights = [degree + [-1]*len(edges), [1]*6 + [0]*len(edges),
               [1, -1, -2, 2, 0, 1] + [-2, 1, -1, 2, 0, 2, -1]]
    totals = {}
    independent = tests = 0
    for x in product(range(2), repeat=6):
        bits = list(x) + [x[i] ^ x[j] for i, j in edges]
        for choice, w in enumerate(weights):
            h = sum(b*a for b, a in zip(bits, w, strict=True))
            terms = [(a, m if b else identity) for b, a in zip(bits, w, strict=True)]
            actual = filled(5, q, terms)
            assert actual == filled(5, q, [(h, m)])
            order = determinant(actual)
            assert order == (1+4*q*h)**2
            assert totals.setdefault(order, h) == h
            if not choice:
                inside = sum(x[i]*x[j] for i, j in edges)
                assert h == 2*inside and (order == 1) == (inside == 0)
                independent += inside == 0
            tests += 1
    assert min(totals.values()) < 0 < max(totals.values())
    print(f"signed readings={tests} distinct scores={len(totals)} "
          f"zero-kernel supports for the face={independent}")


if __name__ == "__main__":
    cycles()
    sparse()
