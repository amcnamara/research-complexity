"""Full-mask signed cylinder and placement tests on the common four-bit controls."""
from collections import defaultdict
from itertools import combinations
from math import comb, factorial, perm
from fractions import Fraction as Q
from slice import Grid, corner, g, total, trade
from coupling import pairs, swap


def subsets(X):
    for j in range(len(X)+1):
        for I in combinations(X, j):
            yield frozenset(I)


def pattern_table(q, n, r):
    inc = defaultdict(int)
    for A, weight in q.items():
        for I in subsets(A):
            if len(I) < r:
                inc[I] += weight
    table = {}
    for j in range(r):
        for T in combinations(range(n), j):
            for I in subsets(T):
                J = frozenset(T)-I
                table[I, J] = sum((-1)**len(V)*inc[I | V] for V in subsets(J))
    return table


def check_weights(table, r):
    # Ordered slots requiring a inside labels and b outside. Collect placements
    # by the unordered inside/outside image sets, restoring their factorials.
    by_size = defaultdict(int)
    for (I, J), v in table.items():
        assert v >= 0
        by_size[len(I), len(J)] += v
    for (a, b), w in by_size.items():
        den = perm(r, a)*perm(2*r, b)
        assert Q(w*factorial(a)*factorial(b), den) == table[frozenset(), frozenset()]
    return len(table)


def test(grid, x):
    r = grid.r
    S = grid.cuts[x]
    D = frozenset(grid.fill[:r])
    a, b = grid.markers[:2]
    f, h = grid.fill[:2]
    q = grid.padded(x)
    law = total((1, q), (-1, swap(D, a, b, f, h)))
    assert sum(law.values()) == sum(q.values())
    assert [A for A, v in law.items() if v < 0] == [D] and law[D] == -1
    assert all(g(len(A & S)) == 0 for A, w in q.items() if w)
    assert sum(w*g(len(A & S)) for A, w in law.items()) == -1
    tie, bad = pairs(q), pairs(law)
    assert bad == total((1, tie), (-1, trade(a, b, f, h)))
    names = corner(bad, 18)
    assert sum((a ^ b).bit_count() for e, p in corner(tie, 18).items()
               for a, b in zip(p, names[e])) == 4
    table = pattern_table(law, 3*r, r)
    if len(S) < r:
        assert table[frozenset(), frozenset(S)] == -1
        return len(S), -1
    return len(S), check_weights(table, r)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for grid in (Grid(5, [(1, 1)]*2, markers=3), Grid(5, [(1, 2), (2, 1)])):
        print("cut size, nonnegative patterns or exposed loss", [test(grid, x) for x in grid.cuts])
    checks = 0
    for r in range(4, 301, 2):
        if r >= 6:
            assert 2*comb(3*r, r) < comb(3*r, 3*r//2)
            checks += 1
    print("two-block exceptions excluded", checks)
