"""Exact tests for the dense and overlapping-region bounds in packing.md."""

from fractions import Fraction as Q
from itertools import combinations
from math import prod

from cycles_check import bond_atoms, distances, join_and_signs, odd, spin_atoms


def expectation(mass, f):
    return Q(sum(w*f(x) for x, w in mass.items()), sum(mass.values()))


def dense(n, strong, weak):
    # All sites marked, matching edges 01, 23, ...
    edges = [(i, j, strong if i//2 == j//2 else weak)
             for i, j in combinations(range(n), 2)]
    actual = bond_atoms(n, edges)
    upper = bond_atoms(n, edges, upper=True)
    spins = spin_atoms(n, edges)
    dist = distances(n, actual, spins)
    marks = (1 << n) - 1

    def count(x):
        return sum(odd(marks, s) for s in set(x))

    def closed(t):
        return (1-t)/(1+t)

    r = expectation(actual, count)
    price = join_and_signs(n, dist, spins)(marks, r)
    lower = n * closed(strong) * closed(weak)**(n-2)
    assert lower == expectation(upper, lambda x: sum(s.bit_count() == 1 for s in set(x)))
    assert lower <= expectation(upper, count) <= r <= price <= n*(1-strong)

    # Overlapping two-vertex windows around a ring, each weight 1/2.
    windows = [(1 << i) | (1 << ((i + 1) % n)) for i in range(n)]

    def hit(x, h):
        return any(c & h == c and odd(marks, c) for c in set(x))

    def hits(x):
        return sum(hit(x, h) for h in windows)

    assert all(hits(x) <= 2*count(x) for x in upper)
    assert all(expectation(upper, lambda x: int(hits(x) >= k)) <=
               expectation(actual, lambda x: int(2*count(x) >= k))
               for k in range(n+1))
    # The Holder calculation with f=16^(-X) uses rational fourth roots.
    lhs = expectation(upper, lambda x: Q(1, 2**hits(x)))**4
    rhs = prod(expectation(upper, lambda x: Q(1, 16 if hit(x, h) else 1)) for h in windows)
    assert lhs <= rhs
    print("complete graph", n, "L, R, W, U", *(f"{float(v):.8g}" for v in
                                               (lower, r, price, n*(1-strong))))


def long_paths():
    n = 6
    paths = [(0, 1, 2), (3, 4, 5)]
    internal = {(0, 1), (1, 2), (3, 4), (4, 5)}
    marks = sum(1 << i for i in (0, 2, 3, 5))
    edges = [(i, j, Q(3, 4) if (i, j) in internal else Q(1, 30))
             for i, j in combinations(range(n), 2)]
    actual = bond_atoms(n, edges)
    upper = bond_atoms(n, edges, upper=True)
    r = expectation(actual, lambda x: sum(odd(marks, c) for c in set(x)))
    lower = Q(0)
    for vertices in paths:
        h = sum(1 << v for v in vertices)
        probability = expectation(upper, lambda x: int(
            any(c & h == c and odd(marks, c) for c in set(x))))
        # Nine inter-path pairs, one chord, two path edges.
        witness = Q(29, 31)**10 * (1-Q(6, 7)**2)
        assert probability >= witness
        lower += probability
    assert lower <= r <= 2
    print("two paths with all chords", "L, R, U", float(lower), float(r), 2)


if __name__ == "__main__":
    dense(4, Q(1, 3), Q(1, 5))
    dense(6, Q(4, 5), Q(1, 20))
    dense(6, Q(1, 9), Q(2, 3))
    long_paths()
