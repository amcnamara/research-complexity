"""Exact diagnostics for row extension, placeholders and the forced loop."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import perm


def check_lift(k):
    """Start with every legal record taking value zero at zero."""
    load = defaultdict(Fraction)
    sources = 0
    for a in range(4):
        den = perm(k-a, 3-a)
        for pins in permutations(range(k), a):
            for f in range(0, 1 << (1 << a), 2):
                sources += 1
                expanded = sum(((f >> (j >> (3-a))) & 1) << j for j in range(8))
                for extra in permutations(set(range(k))-set(pins), 3-a):
                    load[pins+extra, expanded] += Fraction(1, den)
    assert sources == 1+2*k+8*perm(k, 2)+128*perm(k, 3)
    assert len(load) == 128*perm(k, 3)
    assert sum(load.values()) == sources
    peak = sum(Fraction(1, perm(k-a, 3-a)) for a in range(4))
    assert max(load.values()) == peak <= 1+Fraction(3, k-2)
    print("dimension, source count, largest incoming mass", k, sources, peak)


A = (0, 1, 2)
U = (4, 5, 6)
zero = (A, 0)


def copy(names, index):
    return names, sum(((j >> (2-names.index(index))) & 1) << j for j in range(8))


def apply(rows, u):
    v = 0
    for j, (names, f) in enumerate(rows):
        a, b, c = names
        addr = ((u >> a) & 1)*4 + ((u >> b) & 1)*2 + ((u >> c) & 1)
        v |= ((f >> addr) & 1) << j
    return v


def tails(S, P):
    return [u for u in range(1 << len(S)) if apply(P, apply(S, u)) == u]


def check_pivots():
    # Coordinates 0,1,2 are anchors, 3 contains a pivot, 4,5,6 are untouched.
    # In each of positions 3 and 4 one side is pinned to a nonzero anchor function.
    tested = 0
    for side_v, side_u, z in product(range(2), range(2), range(128)):
        S, P = [zero]*7, [zero]*7
        pair = S, P
        for i in A:
            P[i] = copy(A, i)
        for i in U[1:]:
            S[i], P[i] = (U, 0), copy(U, i)
        pair[side_v][3] = (A, 0b11110010)
        pair[side_u][4] = (A, 0b01001110)
        pair[1-side_u][4] = (U, 2*z)
        # Three simultaneous affine equations. A free bit in the untouched
        # block contributes to all three pivots, while four pivot-row bits vary.
        for high in range(16):
            low = (z & 7) ^ (7 if (z >> 4) & 1 else 0) ^ (high & 7) ^ 5
            t = (high << 3) | low
            pair[1-side_v][3] = (U, 2*t)
            assert (t ^ z ^ (t >> 3) ^ (7*((z >> 4) & 1))) & 7 == 5
            assert tails(S, P) == [0]
            tested += 1
    print("asymmetric choices, all 128 tails checked per choice", tested)


def negative():
    # P at an anchor reads the pivot instead of the anchors. The pivot
    # successor copies that anchor and a second fixed tail survives.
    S, P = [zero]*7, [zero]*7
    S[3] = copy(A, 0)
    P[0] = copy((3, 1, 2), 3)
    assert tails(S, P) == [0, 1]
    print("outside anchor feedback, surviving tails", tails(S, P))


if __name__ == "__main__":
    for k in (3, 4, 5, 6):
        check_lift(k)
    check_pivots()
    negative()
