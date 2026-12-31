"""Exact tests for mixing two distinct active sets, in projected coordinates."""
from itertools import combinations, product


def terms(m):
    return [(i,) for i in range(1, m+1)] + list(combinations(range(m+1), 2))


def coeff(A, J):
    I = {0} | A
    return [int(set(t) <= I)*(3-2*len(t)) for t in J]


def tail(X, J):
    return [int(set(t) <= X) for t in J]


def dot(a, b):
    return sum(v*w for v, w in zip(a, b))


def run(m):
    J = terms(m)
    center = [set(A) for A in combinations(range(1, m+1), m//2)]
    columns = [set(i for i, x in enumerate(bits) if x)
               for bits in product((0, 1), repeat=m+1)]
    for A in center:
        a = coeff(A, J)
        for X in columns:
            y = tail(X, J)
            p = int(0 in X)-1
            sigma = dot(a, y) * (-1) - p
            t = len((A | {0}) & X)
            assert 2*sigma == (t-1)*(t-2) and 0 <= sigma <= (m+2)**2
            assert -dot(a, y)-sigma == p
    pairs = 0
    for A, B in combinations(center, 2):
        i, j = min(A-B), min(B-A)
        a, b = coeff(A, J), coeff(B, J)
        c = [max(v, w) for v, w in zip(a, b)]
        y = tail({i, j}, J)
        assert -1+dot(a, y) == -1+dot(b, y) == 0
        assert -1+dot(c, y) == 1
        pairs += 1
    # Further apex price: coefficient 1 on two singles, no penalty
    # except those involving bit 0. Subtract two times the height.
    z = [int(t in [(1,), (2,)])-int(t in [(0, 1), (0, 2)]) for t in J]
    assert all(int(0 in X)-1 + dot(z, tail(X, J)) - 2 < 0 for X in columns)
    assert -1+dot(z, tail({1, 2}, J)) == 1
    return len(center)*len(columns), pairs


if __name__ == "__main__":
    tests = [run(m) for m in range(2, 9)]
    print(sum(t for t, _ in tests), "translation checks,",
          sum(p for _, p in tests), "mixed pairs, 7 strict crossings")
