"""Closed-form example of the fixed observation test in fiber.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


labels = tuple(product(range(6), range(6), range(14)))
N = len(labels)
s = N//6
tiny = F(1, 10**9)


def mate(i):
    a, b, t = i
    return b, a, (t+7) % 14


def monitored(i):
    a, b, t = i
    return {(a, b, (t+h) % 14) for h in (-1, 1)}


def opp(a):
    return (a+3) % 6


def edge(i, j):
    return (i, j) if i < j else (j, i)


def forbidden(i):
    return {i, mate(i)} | monitored(i) | monitored(mate(i))


def incidence(i, j):
    if i[0] == opp(j[0]):
        return N-2
    return s if i[0] == j[0] else 2*s


def check():
    P = {edge(i, mate(i)) for i in labels}
    J = {edge(i, j) for i in labels for j in monitored(i)}
    assert len(P) == N//2 and len(J) == N and not (P & J)
    for r in (1, 2, 3):
        for classes in combinations(range(6), r):
            internal = sum(i[0] in classes and j[0] in classes for i, j in P)
            assert internal == 7*r*r and 100*internal <= 35*s*r
    rev = {i: set() for i in labels}
    for i in labels:
        for u in forbidden(i):
            rev[u].add(i)
    assert all(len(v) <= s//10 for v in rev.values())
    assert all(len(forbidden(i)) <= s//10 for i in labels)
    # In a fixed signed class the neighborhood of one endpoint and
    # the endpoint itself contribute at most three. Its mate contributes
    # one more only when the two are in the same class.
    for i, j in combinations(labels, 2):
        B = {i, j, mate(i), mate(j)} | monitored(i) | monitored(j)
        assert max(Counter(v[0] for v in B).values())*10 <= s

    # The example is a direct realization. It uses a small fixed N
    # and does not invoke the asymptotic sufficient probability estimate.
    scaled = Counter()
    for h in (0, 1, 2, 3, 4, 9, 10, 11, 12):
        seen = set()
        for i in labels:
            a, b, t = i
            j = (opp(a), b, (t+h) % 14)
            assert j not in forbidden(i) and j not in seen
            seen.add(j)
            scaled.update(edge(x, y) for x, y in combinations((i, mate(i), j), 2))
        assert len(seen) == N
    assert all(scaled[e] == 18 for e in P)
    assert all(scaled[e] == 0 for e in J)
    tight = N*s*(N-2)//2 - 6*comb(s, 2)*s
    base = N*tiny/tight
    W = {e: F(scaled[e], 9)*(1-tiny)+base*incidence(*e) for e in combinations(labels, 2)}
    assert sum(W.values()) == 3*N
    assert all(sum(W[edge(i, j)] for j in labels if i != j) == 6 for i in labels)
    assert all(F(1998, 1000) <= W[e] <= F(2002, 1000) for e in P)
    delta = N-sum(W[e] for e in P)
    assert 0 < delta < F(1, 1000)
    assert sum(W[e] for e in J) < delta/2 and min(W[e] for e in J) > 0
    assert max(x for e, x in W.items() if e not in P) < F(1, 2)
    print("labels", N, "observed", len(P)+len(J), "tight", tight, "delta", delta)

    # All four sign products. Different reverse signs and fourteen copies
    # per sign provide repeated witnesses with exactly the same observation.
    n = 0
    for signs in product((0, 1), repeat=3):
        for t in range(14):
            a, b, c = [(j+3*z, j, t) for j, z in enumerate(signs)]
            u, v = (opp(a[0]), 4, t), (opp(b[0]), 5, t)
            assert all(edge(i, j) not in P | J for i, j in combinations((a, b, c, u, v), 2))
            change = Counter()
            for T, d in [((a, b, c), 1), ((b, v, u), 1), ((a, u, b), -1), ((b, v, c), -1)]:
                is_tight = any(i[0] == opp(j[0]) for i, j in combinations(T, 2))
                assert is_tight == (T != (a, b, c))
                assert not is_tight or base+d*base/2 > 0
                for i, j in combinations(T, 2):
                    change[edge(i, j)] += d
            active = {e for e, x in change.items() if x}
            assert len(active) == 4 and not (active & (P | J))
            assert all(sum(x for e, x in change.items() if i in e) == 0 for i in labels)
            assert all(0 < W[e]+change[e]*base/2 < 1 for e in active)
            n += 1
    print("preserving changes", n)


if __name__ == "__main__":
    check()
