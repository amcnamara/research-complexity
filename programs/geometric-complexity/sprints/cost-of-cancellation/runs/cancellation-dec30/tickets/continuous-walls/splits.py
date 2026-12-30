"""Exact split tests for the matrix in (17) and the charge in (25)."""
from itertools import product

from flag_check import rank


def check(p, q):
    labels = tuple(range(p+q))
    edges = list(product(labels[:p], labels[p:]))
    # 2q times (17) and twice its half-split version.
    def matrix(a, b):
        return [[a*(x == u) + b*(y == v) - (a+b)*((x, y) == (u, v))
                 for u, v in edges] for x, y in edges]

    assert rank(matrix(1, 2*q-1)) == p*q
    half_gap = p*q - rank(matrix(1, 1))
    assert half_gap == (p-1)*(q == 2) + (q-1)*(p == 2)

    incidence = [[(v == x) - (v == y) for x, y in edges] for v in labels]
    origin = rank(incidence)
    assert origin == p+q-1
    unit = [[int(e == f) for f in edges] for e in edges]
    count = 0
    for bits in product((0, 1), repeat=p+q):
        fixed = [j for j, (x, y) in enumerate(edges) if bits[x] != bits[y]]
        same = [j for j in range(p*q) if j not in fixed]
        child = [[row[j] for j in same] for row in incidence]
        child_rank = rank(child)
        if not fixed or child_rank != p+q-2:
            continue
        lost = rank(incidence + [unit[j] for j in fixed]) - origin
        parent_nullity = p*q - origin
        child_nullity = len(same) - child_rank
        assert parent_nullity - child_nullity == lost == len(fixed)-1
        count += 1
    assert count == (2**p - 2)*(2**q - 2) + 2*(p+q)
    return count, half_gap


if __name__ == "__main__":
    sizes = list(product(range(2, 5), repeat=2))
    results = [check(p, q) for p, q in sizes]
    print(len(sizes), "sizes,", sum(c for c, _ in results), "splits,",
          "half-split rank losses", [gap for _, gap in results])
