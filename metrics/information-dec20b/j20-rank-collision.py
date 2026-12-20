"""Finite probability controls for j20-rank-collision, exact except for cosine checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import cos, pi, sin
from random import Random


def sign(x):
    return (-1)**x.bit_count()


def transform(v):
    v = v[:]
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2*h):
            for j in range(i, i+h):
                v[j], v[j+h] = v[j]+v[j+h], v[j]-v[j+h]
        h *= 2
    return v


def check_spans(n, seed):
    rng = Random(seed)
    # Two-state rational instruments, including zero entries.
    table = [[1, 0]]
    for _ in range(n):
        a = [[0]*4 for _ in range(2)]
        for row in a:
            for _ in range(7):
                row[rng.randrange(4)] += 1
        table = [[v[0]*a[0][2*x+i]+v[1]*a[1][2*x+i] for i in range(2)]
                 for v in table for x in range(2)]
    p = list(map(sum, table))
    z = sum(p)
    assert z == 7**n
    count = 0
    for t in range(1, n):
        l, r = 2**t, 2**(n-t)
        rows = [p[i*r:(i+1)*r] for i in range(l)]
        pu, pv = list(map(sum, rows)), list(map(sum, zip(*rows)))
        residual = [[z*rows[i][j]-pu[i]*pv[j] for j in range(r)] for i in range(l)]
        for _ in range(6):
            c = [rng.randrange(-10, 11) for _ in range(r)]
            v = [sum(x*y for x, y in zip(row, c)) for row in rows]
            assert max(map(abs, transform(v)))*(2*t+1) >= sum(map(abs, v))
            count += 1
        a = transform(sum(residual, []))
        rho = sum(sum(map(abs, row)) for row in residual)
        assert max(map(abs, a))*(2*t+1)*(2*(n-t)+1) >= rho
        u, w = divmod(max(range(l*r), key=lambda x: abs(a[x])), r)
        if rho:
            assert u and w
            signed = [sum(sign(i & u)*residual[i][j] for i in range(l)) for j in range(r)]
            assert sum(map(abs, signed))*(2*t+1) >= rho
            b = transform(p)
            assert 2*max(abs(b[u*r+w]), abs(b[u*r]))*z*(2*n+1)**2 >= rho
    return count


def shift_test():
    # Actual joint masses for every two-column shift map, allowing repeated columns.
    p = [6, 0, 3, 2, 1, 1, 0, 5]
    a = transform(p)
    aggregate = defaultdict(int)
    cells = 0
    for i, j in product(range(8), repeat=2):
        words = [0, i, j, i ^ j]
        pos = [((s & i).bit_count() % 2)+2*((s & j).bit_count() % 2) for s in range(8)]
        for b in range(4):
            v = [sum(sign(b & z)*p[y ^ x] for z, x in enumerate(words)) for y in range(8)]
            assert transform(v) == [4*c if pos[s] == b else 0 for s, c in enumerate(a)]
            for s in range(8):
                if pos[s] == b:
                    aggregate[s] += sum((2*v[y]-a[s]*sign(y & s))**2 for y in range(8))
            cells += 8
    for s in range(8):
        assert aggregate[s] == 8*16*(sum(c*c for c in a)-a[s]**2)
    return cells


def tiny_change():
    # A prefix near impossible under fair coins but common under the true law.
    n = 8
    p = [F(1, 2**(200+n))]*(2**n)
    p[3] += 1-F(1, 2**200)
    prob = [sum(x for i, x in enumerate(p) if i ^ z == 3) for z in range(2**n)]
    assert prob[0] > F(99, 100) and sum(prob)/len(prob) == F(1, 256)


def cosine(n):
    l = n//2
    a = [pi*(l-2*i.bit_count())/4 for i in range(2**l)]
    mass = [(1+(cos(x+y)-2**(-l))/2)/2**n for x, y in product(a, repeat=2)]
    val = sum(p*sin(x)*sin(y) for p, (x, y) in zip(mass, product(a, repeat=2)))
    assert abs(val + 1/8) < 1e-12 and min(mass) > 0
    assert abs(max(map(abs, transform(mass)[1:]))-2**(-l-1)) < 1e-12
    return 2**n


if __name__ == "__main__":
    print("signed columns", sum(check_spans(n, seed) for n in range(2, 10) for seed in range(20)))
    print("shift cells", shift_test())
    tiny_change()
    print("cosine cells", sum(cosine(n) for n in range(4, 16, 2)))
