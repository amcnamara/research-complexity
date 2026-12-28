"""Exact small restrictions, guards and two-density price checks."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def protected():
    g, n, d = 4, 7, 3
    groups = range(g)
    elements = range(n)
    questions = [(set(e), v) for e in combinations(groups, 2) for v in elements]
    principal = [(i, set(A)) for i in groups for A in combinations(elements, d)]
    rows = [set(j for j, (i, A) in enumerate(principal)
                if i in e and v not in A) for e, v in questions]
    gguard = [{j for j, (i, A) in enumerate(principal) if i == k} for k in groups]
    cguard = [{j for j, (_, A) in enumerate(principal) if k in A} | {len(principal)+k}
              for k in elements]
    missing = 0
    for (e, v), row in zip(questions, rows):
        for j, (i, A) in enumerate(principal):
            if j not in row:
                witness = gguard[i] if i not in e else cguard[v]
                assert j in witness and not (row & witness)
                missing += 1
    return missing


def restrictions():
    n, d = 7, 4
    ground = set(range(n))
    sets = [set(a) for t in range(n+1) for a in combinations(ground, t)]
    cases = [(set(A), v) for A in combinations(ground, d//2) for v in ground-set(A)]
    for T in sets:
        count = sum(A <= T and v not in T for A, v in cases)
        assert count*(d//2+1) <= len(cases)
    singleton = extensions = 0
    for A0, v in cases:
        # All possible pairs of surviving ordinary terms, one per endpoint.
        survivors = [T for T in sets if A0 <= T and v not in T]
        for left, right in product(survivors, repeat=2):
            if any(T == ground-{v} for T in (left, right)):
                singleton += 1
                continue
            A = A0 | {min(ground-T-{v}) for T in (left, right)}
            A.update(sorted(ground-A-{v})[:d-len(A)])
            assert len(A) == d and v not in A
            assert all(not A <= T for T in (left, right))
            extensions += 1
    return len(sets)*len(cases), singleton, extensions


def cap():
    for g in range(8, 136, 2):
        H = d = g*g
        b0, b1 = 1-F(1, g*d), 1-F(1, 4*d)
        if g <= 16:
            assert b0**d >= 1-F(1, g) and b1**d >= F(3, 4)
        u0, u1 = 1-F(4, g), F(4, g)
        l0, l1 = u0/(1-F(1, g)), u1/F(3, 4)
        assert 2*l0+l1 <= 2
        assert H*l0/(1-b0)+comb(H, 2)*l1/(1-b1) <= 12*g**5
    return 64


if __name__ == "__main__":
    print("principal additions excluded", protected())
    print("restrictions, singleton obstructions, extensions", restrictions())
    print("two-density caps", cap())
