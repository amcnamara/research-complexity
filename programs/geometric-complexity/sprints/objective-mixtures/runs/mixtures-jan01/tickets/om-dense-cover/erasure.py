"""Exact incidence tests for the four-pair blocks of erasure.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

stats = Counter()


def add(r, a, s):
    for k, x in s.items():
        y = r.get(k, 0) + a*x
        if y:
            r[k] = y
        elif k in r:
            del r[k]


def edge(i, j):
    return (i, j) if i < j else (j, i)


def incidence(t):
    return {e: F(1) for e in combinations(sorted(t), 2)}


def basis(triples):
    # Echelon rows with their expansions in the original tight atoms.
    pivots = {}
    for t in triples:
        v, coeff = incidence(t), {t: F(1)}
        while v:
            k = min(v)
            a = v[k]
            if k not in pivots:
                pivots[k] = ({i: x/a for i, x in v.items()}, {i: x/a for i, x in coeff.items()})
                break
            u, row = pivots[k]
            add(v, -a, u)
            add(coeff, -a, row)
    return pivots


def four(p, q):
    assert p != q
    return {edge(2*p+i, 2*q+j): F(1) for i, j in product((0, 1), repeat=2)}


def hidden(m):
    G = {}
    for i, j, s in [(0, 3, 1), (1, 2, 1), (0, 1, -1), (2, 3, -1)]:
        add(G, F(s, 6), four(i, j))
    cols = {None: G}
    for i, j in combinations(range(m), 2):
        A, B = 4*(i//2), 4*(j//2)
        K = {}
        if A == B:
            add(K, F(3, 2), G)
            add(K, F(-1, 2), four(A, A+3))
            add(K, F(1, 2), four(A, A+1))
            C = 0 if A else 4
            for u in range(C, C+4):
                add(K, F(1, 8), four(u, A+3))
                add(K, F(-1, 8), four(u, A+1))
        else:
            for a, b in product((0, 1), repeat=2):
                add(K, F((-1)**(a+b), 4), four(A+a*(2-i%2), B+b*(2-j%2)))
        cols[i, j] = K
    return cols


def check_kernel(v, n):
    for i in range(n):
        assert sum(v.get(edge(i, j), 0) for j in range(n)) == 0
        assert not v.get(edge(i, i ^ 1), 0)
        for j in range(n):
            assert v.get(edge(i, j), 0) == v.get(edge(i ^ 1, j), 0)


def dual(labels, v, key):
    def entry(i, j):
        (x, s), (y, t) = labels[i], labels[j]
        if key is None:
            return F(-1, 2)+F(-3*s*t, 2)*int(x == y)
        return s*t*int(edge(x, y) == key)
    return sum(value*entry(i, j) for (i, j), value in v.items())


def blocks(l):
    m, n = 2*l, 8*l
    labels = [(2*r+b, z[b]) for r in range(l) for z in product((1, -1), repeat=2)
              for b in (0, 1)]
    tight = [t for t in combinations(range(n), 3) if
             any((labels[i][0], -labels[i][1]) == labels[j] for i, j in combinations(t, 2))]
    p = basis(tight)
    assert len(p) == comb(n, 2)-1-comb(m, 2)
    cols = hidden(m)
    for k, v in cols.items():
        check_kernel(v, n)
        for j in cols:
            assert dual(labels, v, j) == int(k == j)
            stats["dual entries"] += 1
    # One unit per chosen pair, four legal completions of equal mass.
    base = Counter()
    for i in range(0, n, 2):
        for u in [i, i+1]:
            a, s = labels[u]
            for k, tag in enumerate(labels):
                if tag == (a, -s):
                    base[tuple(sorted((i, i+1, k)))] += 1
    assert set(base) <= set(tight) and sum(base.values()) == 2*n
    W = Counter()
    for t, x in base.items():
        W.update({e: x for e in combinations(t, 2)})
    for i, j in combinations(range(n), 2):
        assert (W[i, j] == 4 if i ^ 1 == j else W[i, j] <= 2)
    # Positive mass on every tight triple. Distinct powers of two fix
    # every physical edge order, much smaller than the main lead.
    boost = 1 << (len(tight)+50)
    anchor = {t: boost*base[t]+(1 << (20+j)) for j, t in enumerate(tight)}
    W = Counter()
    for t, x in anchor.items():
        W.update({e: x for e in combinations(t, 2)})
    order = sorted(W, key=W.get)
    assert len(order) == len(set(W.values())) == comb(n, 2)
    representatives = {tag: i for i, tag in enumerate(labels)}
    cases = 0
    for bits in combinations(range(m), 3):
        for s, t in product((1, -1), repeat=2):
            moving = sorted(representatives[a, b] for a, b in zip(bits, (1, s, t)))
            change = {}
            add(change, F(-3, 2), cols[None])
            for i, j in combinations(moving, 2):
                (a, x), (b, y) = labels[i], labels[j]
                add(change, x*y, cols[edge(a, b)])
            check_kernel(change, n)
            residual = incidence(moving)
            add(residual, -1, change)
            coeff = {}
            while residual:
                k = min(residual)
                vec, row = p[k]
                d = residual[k]
                add(residual, -d, vec)
                add(coeff, d, row)
            assert sum(coeff.values()) == 1
            actual = incidence(moving)
            for f, d in coeff.items():
                assert f in anchor and d < anchor[f]
                add(actual, -d, incidence(f))
            assert actual == change
            raw = [W[e]+actual.get(e, 0) for e in order]
            assert all(x < y for x, y in zip(raw, raw[1:]))
            assert raw[-n//2]-raw[-n//2-1] > F(sum(anchor.values()), 2*n)
            assert raw[-n//2] > (1-F(1, 32*n))*raw[-1]
            stats["patterns"] += 1
            stats["most corrected atoms"] = max(stats["most corrected atoms"], len(coeff))
            cases += 1
    print(n, "labels", len(tight), "tight", len(p), "rank", len(cols), "changes", cases, "patterns")


if __name__ == "__main__":
    for size in (2, 3, 4):
        blocks(size)
    print(dict(stats))
