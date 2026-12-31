"""Finite stress tests for the shared masks and two-digit correction."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod

from check import full


def check_masks(u):
    n = u**2
    # The j-th mask at the p-th flattened coordinate is (p+1)**j.
    v = [tuple(t**j for j in range(u)) for t in range(1, n + u + 1)]
    # The first n rows are also the flattened-coordinate evaluation matrix.
    # Any support of size <= n-2u plus one output column misses >= u rows.
    for columns in combinations(v[:n], u):
        assert full(columns)
    for rows in combinations(v, u):
        assert full(rows)
    stored = [tuple((i == p) + sum(a*b for a, b in zip(vi, vp))
                    for p, vp in enumerate(v[:n])) for i, vi in enumerate(v)]
    assert all(all(x > 0 for x in row) for row in stored)
    assert all(full([row[j:j+u] for j in range(0, n, u)]) for row in stored)
    # Interpolate each hidden mask combination from the final u labels.
    nodes = range(n+1, n+u+1)
    for i in range(n):
        c = [prod(Fraction(i+1-h, t-h) for h in nodes if h != t) for t in nodes]
        for p in range(n):
            assert stored[i][p] - sum(c[j]*stored[n+j][p] for j in range(u)) == (i == p)
    print(f"u={u}: {comb(n,u)} coordinate minors, {comb(n+u,u)} label minors, "
          f"{n} matrix units recovered from the same {u} corrections")


def check_digits(u):
    b, K = u**2, u**4
    # Retained a are in the hyperplane a_last = sum(a_first).
    # Differences have first coordinates divisible by three.
    def lift(x):
        h = tuple(1+3*i for i in x)
        return (*h, sum(h))

    A = {lift(x) for x in product(range(b), repeat=u-1)}
    origin = lift([0]*(u-1))
    assert all(0 <= a_i < K for a in A for a_i in a)
    # Disjoint first expansion along the final coordinate.
    Q = {(*a[:-1], a[-1]+i) for a in A for i in range(u)}
    assert len(Q) == u*len(A)
    for x in product(range(b), repeat=u):
        a = lift(x[:-1])
        assert a in A and origin in A
        correction = x[-1] - sum(x[:-1])
        total = tuple(ai-bi + (3*correction if j == u-1 else 0)
                      for j, (ai, bi) in enumerate(zip(a, origin)))
        # Coefficientwise identity after clearing denominator three.
        assert total == tuple(3*i for i in x)
    for i in range(K):
        hi, lo = divmod(i, b)
        assert hi < b and lo < b and hi*b+lo == i
    print(f"u={u}: {len(A)} retained queries, {len(Q)} distinct translates, "
          f"{b**u} digit identities, all {K} scalar radix splits")


if __name__ == "__main__":
    check_masks(4)
    check_digits(4)
