"""Distinct left columns, short independent directions and one joint kernel."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def basis(t, nodes):
    coef = [Q(1)]
    for u in nodes:
        if u == t:
            continue
        nxt = [Q(0)]*(1+len(coef))
        for j, v in enumerate(coef):
            nxt[j] -= u*v/(t-u)
            nxt[j+1] += v/(t-u)
        coef = nxt
    return coef


def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def run():
    m, d, q = 3, 5, 3
    p = 2*m+q-1
    H = 71
    words = [(x, 0) for x in range(2**d) if x.bit_count() <= 2]
    words += [(x, 1 << j) for j in range(m) for x in range(2**d) if x.bit_count() <= 1]
    probes = list(product(range(2**d), range(2**m)))
    directions = []
    checked = mixed = 0
    for group, (i, sign) in enumerate(product(range(d-q), (-1, 1))):
        nodes = list(range(1+group*p, 1+(group+1)*p))
        poly = {t: basis(t, nodes) for t in nodes}
        c = {t: poly[t][m-1] for t in nodes}
        n = {t: tuple(poly[t][-1]*t**k for k in range(q)) for t in nodes}
        directions.extend(n.values())
        for t in nodes:
            assert poly[t][-1] == Q(1, prod(t-u for u in nodes if u != t))
        for j, r in product(range(m), repeat=2):
            assert sum(t**(j+m-1-r)*c[t] for t in nodes) == (j == r)
            for k in range(q):
                assert sum(t**(j+m-1-r)*n[t][k] for t in nodes) == 0

        a = {(t, y): sum(Q(1-2*((y >> j) & 1), 2)*t**(m-1-j) for j in range(m))
             for t in nodes for y in range(2**m)}
        pert, signal = {}, {}
        for t in nodes:
            for x, y in probes:
                dot = sum(n[t][k]*((x >> (d-q+k)) & 1) for k in range(q))
                pert[t, x, y] = dot*a[t, y]
                signal[t, x, y] = sign*c[t]*((x >> i) & 1)*a[t, y]
            mean = sum(pert[t, x, y] for x, y in words)/len(words)
            for x, y in probes:
                pert[t, x, y] -= mean
            assert sum(pert[t, x, y] for x, y in words) == 0
        C = 1 + max(abs(signal[k])+H*abs(pert[k]) for k in signal)
        val = {k: C+signal[k]+H*pert[k] for k in signal}
        assert min(val.values()) > 0

        for j in range(m):
            for x, y in probes:
                got = sum(t**j * (val[t, x, y]-C) for t in nodes)
                assert got == sign*((x >> i) & 1)*Q(1-2*((y >> j) & 1), 2)
                checked += 1
            for t, k in product(nodes, range(d)):
                v = val[t, 1 << k, 1 << j]-val[t, 1 << k, 0]-val[t, 0, 1 << j]+val[t, 0, 0]
                expected = sign*c[t]*(k == i) + (H*n[t][k-d+q] if k >= d-q else 0)
                assert v == -expected*t**(m-1-j)
                mixed += 1

    triples = 0
    for a, b, c in combinations(directions, 3):
        assert det3(a, b, c) != 0
        triples += 1
    print("Centered readings:", checked, "mixed entries:", mixed, "independent triples:", triples)


if __name__ == "__main__":
    run()
