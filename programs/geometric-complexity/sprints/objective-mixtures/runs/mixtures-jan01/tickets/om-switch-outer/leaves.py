"""Exact two-mask admission and slack readings for leaves.md."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, isqrt

from charges import budget, data, loss


def estimates():
    n = 0
    for j in range(49, 400):
        for r in (j*j, j*j+2*j):
            k, t = 3*r, isqrt(r)
            C = 32*comb(k, 2)*(12*r+2)**2+2
            N = 2*r+t
            eta = Q(12*k+3*k*k+k*(36+12*k+3*k*k), C)
            p2 = Q(2*t*(t-1), N*(N-1))
            assert p2 <= Q(1, 2*r)
            assert (r-2)*p2+eta < Q(15, 16)
            assert 1+comb(t//16, 2)*p2 <= Q(9, 8)
            assert Q(2*t*(t//16), N) <= Q(1, 16)
            assert Q(9, 8)+eta <= 2*Q(15, 16)
            assert 1 <= t//4 < t//2 < r//2 and 7*N//8 >= r
            n += 1
    return n


def fixtures():
    # Small direct instances exercise padding and both choices of shift.
    # Use a test layer of two labels for visibility at these small sizes.
    rows = [0, 0]
    entries = [0, 0]
    for r, s, u, b in [(6, 2, 0, 4), (6, 3, 1, 6), (7, 3, 2, 4),
                       (7, 2, 3, 1), (8, 2, 3, 0), (8, 2, 4, 3)]:
        a = 2
        U, L = set(range(u)), set(range(u, u+r))
        D = set(range(u, 3*r-b))
        pool = sorted(set(range(3*r))-U-D)+sorted(D-L)
        m = max(a, r-b)
        assert m <= s or (u >= 3 and m <= 4*s)
        c = 4 if m > s else 0
        for I in map(set, combinations(sorted(L), a)):
            A = frozenset(I | set(pool[:r-a]))
            assert A & L == I and not A & U and len(A & D) == m
            assert len(A) == r
            law = {A: 1}
            if c:
                extra = frozenset(set(range(3)) | set(pool[:r-3]))
                assert len(extra) == r and len(extra & U) == 3 and not extra & L
                law[extra] = c
            _, T, G = data(law, U, D, s)
            assert T <= s*G
            assert budget(law, U, D, s) == bool(c)
            rows[bool(c)] += 1
            # Recompute the pair-coordinate expression directly.
            edge = {(i, j): sum(v for a0, v in law.items() if i in a0 and j in a0)
                    for i, j in combinations(range(3*r), 2)}
            assert sum(edge.values()) == (1+c)*comb(r, 2)
            P = {i: Q(sum(v for e, v in edge.items() if i in e), r-1) for i in U | L}
            for size in range(r+1):
                for W in map(set, combinations(sorted(L), size)):
                    V = U | W
                    val = 1+c-sum(P[i] for i in V)+sum(edge[e] for e in combinations(sorted(V), 2))
                    hits = len(I & W)
                    assert val == loss(hits)+c and val >= 0
                    if hits == 0:
                        assert val == 1+c
                    if hits == 1:
                        assert 5*val <= 4*(1+c)
                    entries[bool(c)] += 1
    return rows, entries


if __name__ == "__main__":
    print("layer bounds", estimates())
    print("rows and entries by shift", fixtures())
