"""Finite unscaled tests of the second-order panel comparison."""
from functools import cache
from itertools import combinations, product
from math import comb
from fractions import Fraction as F


def subsets(n, k):
    for s in combinations(range(n), k):
        yield sum(1 << i for i in s)


def chi(i, x):
    return (-1)**((i & x).bit_count())


def words(n, panel):
    return [x for x in range(1 << n) if not x & ~panel]


@cache
def row(n, s, x):
    triples = tuple(subsets(n, 3))
    inside = {i: chi(i, x) for i in triples if not i & ~s}
    edges = {(i, j): chi(i ^ j, x) for i, j in combinations(triples, 2)
             if i & ~s and (i & ~s) == (j & ~s)}
    assert not any(i in inside or j in inside for i, j in edges)
    return inside, edges


def polynomial():
    cases = 0
    for n, k in ((5, 3), (6, 4), (7, 5), (8, 4)):
        triples = tuple(subsets(n, 3))
        g = {i: (j*7 % 23)-11 for j, i in enumerate(triples)}
        full = [sum(g[i]*chi(i, x) for i in triples) for x in range(1 << n)]
        diag = sum(v*v for v in g.values())
        for s in subsets(n, k):
            for x in words(n, s):
                u, mat = row(n, s, x)
                h = sum(g[i]*v for i, v in u.items())
                centered = h*h-sum(g[i]**2 for i in u)
                j = sum(g[a]*g[b]*v for (a, b), v in mat.items())
                vals = [full[x | y] for y in words(n, (~s) & ((1 << n)-1))]
                assert sum(vals) == len(vals)*h
                assert sum(z*z-diag for z in vals) == len(vals)*(centered+2*j)
                cases += 1
    return cases


def adaptive():
    n, k, t = 6, 4, 3
    panels = list(subsets(n, k))
    paths = 0
    totals = [0]*3

    def visit(a, history, m, mat):
        nonlocal paths
        if a == t:
            paths += 1
            totals[0] += sum(v*v for v in m.values())
            totals[1] += sum(v*v for v in mat.values())
            totals[2] += sum(2*m.get(i, 0)*m.get(j, 0)*v for (i, j), v in mat.items())
            return
        s = panels[(13*history+5*a) % len(panels)]
        for x in words(n, s):
            u, b = row(n, s, x)
            mm, bb = m.copy(), mat.copy()
            for i in u:
                mm[i] = mm.get(i, 0)+u[i]
            for e in b:
                bb[e] = bb.get(e, 0)+b[e]
            visit(a+1, history*61+x, mm, bb)

    visit(0, 0, {}, {})
    w = len(row(n, panels[0], 0)[1])
    assert totals == [paths*t*comb(k, 3), paths*t*w, 0]
    return paths, totals


def logarithm():
    # Evaluate all four homogeneous coefficients by forward convolution.
    cases = 0
    for h, v, j in product(range(-4, 5), repeat=3):
        c = F(h*h-v, 2)+j
        power = [F(1)]+[F(0)]*4
        log = [F(0)]*5
        for degree in range(1, 5):
            power = [F(0)]+[h*power[i-1]+(c*power[i-2] if i >= 2 else 0)
                            for i in range(1, 5)]
            log = [s+(-1)**(degree+1)*p/degree for s, p in zip(log, power)]
        assert log == [0, h, j-F(v, 2), -F(h**3, 6)+F(v*h, 2)-h*j,
                       F(h**4-2*v*h*h-v**2, 8)+F((h*h+v)*j-j*j, 2)]
        cases += 1
    return cases


if __name__ == "__main__":
    print("completed panels", polynomial())
    print("adaptive histories, squared sums and mixed total", adaptive())
    print("log expansions", logarithm())
