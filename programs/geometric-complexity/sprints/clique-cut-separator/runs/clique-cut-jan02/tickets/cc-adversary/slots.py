"""Exact small-instance tests for slots.md. No numerical tolerances."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def pairs(masks):
    return Counter(e for mask in masks for e in combinations(sorted(mask), 2))


def loss(j):
    return (j-1)*(j-2)//2


def anchor(m=4):
    r = 4*m
    variables = set(range(3*m))
    marker = 3*m
    helpers = set(range(marker+1, 4*m-1))
    padding = set(range(4*m-1, 4*m-1+r-m))
    G = {e for e in combinations(range(4*m-1), 2) if e[0] < 3*m}
    A0 = {0, 1} | set(range(2*m, 3*m-2))
    rows = [{2*i+v for i, v in enumerate(bits)} | {marker}
            for bits in product((0, 1), repeat=m)]
    assert all(len(S & A0) == 1 for S in rows)
    outside = None
    W = {}
    checks = 0
    for A in map(frozenset, combinations(variables, m)):
        masks = [A | padding] + [padding | helpers | {marker, i} for i in variables-A]
        assert all(len(mask) == r for mask in masks)
        w = pairs(masks)
        W[A] = w
        assert all(w[e] <= 1 for e in G)
        fixed = {e: n for e, n in w.items() if e not in G}
        if outside is None:
            outside = fixed
        assert outside == fixed
        for S in rows:
            assert sum(loss(len(S & mask)) for mask in masks) == loss(len(S & A))
            checks += 1
    T, L = 1 << 17, 100*m
    for S in rows:
        u, v = sorted(S)[:2]
        D = frozenset(range(2*m, 3*m))
        f, h, g = sorted(D)[:3]
        A1, A2, A12 = D-{f}|{u}, D-{h}|{v}, D-{f,h}|{u,v}
        extra = D-{g}|{u}
        listed = [A1, A2, A12, extra]
        delta = W[D].copy()
        delta.subtract(W[A1])
        delta.subtract(W[A2])
        delta.update(W[A12])
        assert {e:x for e,x in delta.items() if x} == {
            (u,v): 1, (f,h): 1, (u,h): -1, (v,f): -1}
        assert all(loss(len(S & A)) == 0 for A in listed)
        for e in G | set(outside):
            x = (T-len(listed)*L)*W[frozenset(A0)][e] + sum(L*W[A][e] for A in listed)
            if e in G:
                assert all(0 <= x+j*delta[e] <= T+1 for j in (-1, 0, 1))
            else:
                assert x-delta[e] == T*outside[e]
        assert loss(len(S & D)) == 1 and all(loss(len(S & A)) == 0
                                                for A in (A1, A2, A12))
    return checks


def switches():
    n = 0
    top = 1 << 10
    for u in range(1, 64):
        for h in range(6, 10):
            bit = 1 << h
            for a in range(18):
                high_p = (a+(a % 2))*top
                high_n = (a % 2)*top
                for ends in (((u, 0), (u+bit, bit)),
                             ((bit, bit-u), (2*bit, 2*bit-u))):
                    for p, q in ends:
                        assert (p & high_p) == 0 and (q & high_n) == 0
                        assert (p | high_p) - (q | high_n) == u+a*top
                    n += 1
    return n


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def basis():
    # The two largest vectors share a slot. A basis is allowed only one.
    slots = [[(7, 0), (0, 8)], [(3, -4), (2, 3)], [(2, 1), (-1, 1)],
             [(1, 1), (1, -1)], [(-2, -1), (0, 0)]]
    choices = [(i, j, a, b) for i, j in combinations(range(len(slots)), 2)
               for a in slots[i] for b in slots[j]]
    i, j, a, b = max(choices, key=lambda row: abs(det(*row[2:])))
    cases = 0
    for ix, vectors in enumerate(slots):
        if ix in (i, j):
            continue
        for v in vectors:
            for sign in (-1, 1):
                coeff = (F(sign*det(v, b), det(a, b)), F(sign*det(a, v), det(a, b)))
                assert max(map(abs, coeff)) <= 1
                for f in product(range(-5, 6), repeat=2):
                    def read(x):
                        return x[0]*f[0]+x[1]*f[1]
                    assert sum(c*read(x) for c, x in zip(coeff, (a,b))) == sign*read(v)
                    assert sum(max(0, read(x) if c >= 0 else -read(x))
                               for c, x in zip(coeff, (a,b))) >= sign*read(v)
                    cases += 1
    return cases


def budget():
    cases = 0
    for m in [4, 16, 64, 257, 4000]:
        g = comb(4*m-1, 2)
        L = 100*m
        b = (1000*(m+1)**2).bit_length()
        levels = (4*(g+4)*L-1).bit_length()
        t = b + levels
        width = t+1+(2*m+2).bit_length()
        assert ((2*m+2) << t) + (1 << t) < 1 << width
        assert (1 << levels)//2 - (g+5)*L >= L
        steps = 8*levels*g
        for r in [4*m, 128*m, m**3]:
            k = 3*r
            d = comb(k,2)
            w_floor = d*d*k*(d-1)
            blocks = w_floor//width
            a = blocks*k*k//(16*m*steps)
            assert a > 0 and k*k >= (4*m-1)*(k+2*steps*a//blocks)
            cases += 1
    return cases


if __name__ == "__main__":
    print("Compensated columns and rows", anchor())
    print("Padded switches", switches())
    print("Distinct-slot discounts", basis())
    print("Width and independent set checks", budget())
