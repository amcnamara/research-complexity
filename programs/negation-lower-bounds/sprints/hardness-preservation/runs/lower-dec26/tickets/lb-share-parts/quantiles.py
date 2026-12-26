"""Rational checks for the common mixture. No sampling or numerical logs."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def graph_layers(w):
    edges = list(combinations(range(w), 2))
    Q = len(edges)
    masks = [sum(1 << edges.index(pair) for pair in combinations(C, 2))
             for C in combinations(range(w), (w+1)//2)]
    totals = [0] * (Q+1)
    for word in range(1 << Q):
        if all(word & mask for mask in masks):
            totals[word.bit_count()] += 1
    return [F(t, comb(Q, s)) for s, t in enumerate(totals)]


def mass(N, M, h, k):
    return F(comb(N, k) * comb(M-N, h-k), comb(M, h))


def upper(N, M, h, r):
    out = {}
    for k in reversed(range(max(0, h-(M-N)), min(h, N)+1)):
        w = mass(N, M, h, k)
        out[k] = min(F(1), r/w)
        r -= w*out[k]
    assert r == 0
    return out


def check(p, D, B):
    A = F(1, 16)
    Q = len(p)-1
    N, rem = divmod(Q, D)
    M = D*N
    pivot = next(i for i, x in enumerate(p) if x >= A/2)
    c = p[pivot]
    assert c < A and all(x <= y for x, y in zip(p, p[1:]))
    table = {}
    # h is the total in all large classes and l the remainder count.
    for h, l in product(range(M+1), range(rem+1)):
        s = h+l
        amp = 0 if p[s] <= B else max(0, A-max(F(0), p[s]-c)/2)
        r = (min(c, p[s])-B)/A + max(0, p[s]-c)
        f = upper(N, M, h, r) if amp else {}
        for k in range(max(0, h-M+N), min(N, h)+1):
            table[k, h-k, l] = p[s]+amp*(f[k]-r) if amp else p[s]
    assert all(isinstance(value, F) for value in table.values())
    assert min(table.values()) == 0 and max(table.values()) == 1
    for z, val in table.items():
        for axis, m in enumerate((N, M-N, rem)):
            if z[axis] == m:
                continue
            nxt = tuple(x+(axis == i) for i, x in enumerate(z))
            assert val <= table[nxt], (D, z, nxt, val, table[nxt])

    # Sum the actual masses weighted by their orbit sizes. The designated
    # class is uniform. A named large edge has chance 1/D to be in it.
    totals = [F(0)]*(Q+1)
    inc = [F(0)]*(Q+1)
    rest = [F(0)]*(Q+1)
    for (k, j, l), val in table.items():
        s = k+j+l
        n = comb(N, k)*comb(M-N, j)*comb(rem, l)
        totals[s] += n*val
        inc[s] += n*val*(F(k, D*N) + F((D-1)*j, D*(M-N)))
        if rem:
            rest[s] += n*val*F(l, rem)
    assert all(totals[s] == p[s]*comb(Q, s) for s in range(Q+1))
    for s in range(Q+1):
        for counts in ([inc, rest] if rem else [inc]):
            assert counts[s] == totals[s]*F(s, Q)
            assert totals[s]-counts[s] == totals[s]*F(Q-s, Q)
    return len(table), len(set(table.values()))-1


def synthetic(Q):
    B = F(1, 2**14)
    ps = [F(0)] * 8 + [B/2] + [B+u/16 for u in (F(1, 100), F(2, 25),
           F(11, 50), F(1, 2))] + [F(1, 10), F(7, 50), F(17, 100)]
    ps += [F(1)] * (Q+1-len(ps))
    return ps, B


if __name__ == "__main__":
    for w, Ds in [(5, (5,)), (7, (7, 10))]:
        layers = graph_layers(w)
        for D in Ds:
            print("HC w, D, (entries, thresholds)", w, D, check(layers, D, F(1, 2**20)))
    checks = 0
    count = 0
    for D, N, rem in product((32, 40, 48), (2, 3, 4), range(4)):
        p, B = synthetic(N*D+rem)
        size, rules = check(p, D, B)
        checks += 1
        count += size
    print("synthetic profiles, entries", checks, count)
