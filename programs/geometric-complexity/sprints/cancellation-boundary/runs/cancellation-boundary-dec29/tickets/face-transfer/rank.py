"""Exact tests of signed block directions in quotient spaces. Small fixed cases."""
from fractions import Fraction
from itertools import combinations, product


def rank(rows):
    pivot_rows = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j in sorted(pivot_rows):
            if v[j]:
                v = [a - v[j]*b for a, b in zip(v, pivot_rows[j])]
        for j, a in enumerate(v):
            if a:
                pivot_rows[j] = [x/a for x in v]
                break
    return len(pivot_rows)


def groups(n, t, prefix=(0,)):
    """All unsigned partitions up to permutations of block names."""
    if len(prefix) == n:
        if max(prefix) == t-1:
            yield prefix
        return
    for i in range(min(t, max(prefix)+2)):
        yield from groups(n, t, prefix+(i,))


def directions(block, signs):
    t = max(block)+1
    return [tuple(signs[u]*signs[v] if {block[u], block[v]} == {i, j} else 0
                  for u, v in combinations(range(len(block)), 2))
            for i, j in combinations(range(t), 2)]


def concentrated():
    # All coordinates off the first h labels can move in the summand.
    # The quotient is coordinate deletion. Signs cannot change zero supports.
    n, t = 8, 4
    for h in (2, 3):
        values = []
        for b in groups(n, t):
            seen = {tuple(sorted((b[i], b[j]))) for i, j in combinations(range(n), 2)
                    if i < h and b[i] != b[j]}
            values.append(len(seen))
        assert len(values) == 1701
        assert max(values) == {2: 5, 3: 6}[h]
        print(h, "hubs,", len(values), "partitions, max quotient rank", max(values))


def dense():
    # Variation V = all vectors (z_i+z_j)_{i<j}. Every pair can vary.
    n, t = 12, 4
    edges = list(combinations(range(n), 2))
    stars = [tuple(int(i in e) for e in edges) for i in range(n)]
    block = tuple(i//3 for i in range(n))
    signs = tuple((-1)**i for i in range(n))
    basis = directions(block, signs)
    assert rank(stars) == n and rank(stars + basis) == n+6
    # Test the cut-face affine dictionary without optimization.
    for y in product((0, 1), repeat=t):
        x = [y[block[i]] ^ (signs[i] == -1) for i in range(n)]
        out = [x[i] ^ x[j] for i, j in edges]
        const = [int(signs[i] != signs[j]) for i, j in edges]
        for (i, j), v in zip(combinations(range(t), 2), basis):
            if y[i] != y[j]:
                const = [a+b for a, b in zip(const, v)]
        assert out == const
    print("Dense star variation: dimension 12, recovered 6 independent directions")


def cancellations():
    # Quotient records signed sums on each pair of distinct two-vertex groups.
    # A fixed unsigned assignment can fail, the signed one need not.
    b = (0, 0, 1, 1, 2, 2)
    unsigned = directions(b, (1,)*6)
    signed = directions(b, (1, -1)*3)
    rows = lambda vectors: [[sum(a*b for a, b in zip(x, v)) for v in signed]
                            for x in vectors]
    assert rank(rows(unsigned)) == 0 and rank(rows(signed)) == 3
    print("Fixed grouping: quotient ranks 0 without signs and 3 with signs")


def anchor():
    # Finite check of the sign choice when cancellation is maximally uneven.
    # Two rows and two columns, no random or floating-point rank decisions.
    matrices = [v for v in product((-1, 0, 1), repeat=4)]
    def r(v):
        return 2 if v[0]*v[3] != v[1]*v[2] else int(any(v))
    tight = 0
    for a, b in product(matrices, repeat=2):
        best = max(r(tuple(y+s*x for x, y in zip(a, b))) for s in (-1, 1))
        assert r(a) <= 2*best
        tight += r(a) == 2*best == 2
    assert tight > 0
    print("Anchor inequality:", len(matrices)**2, "tests,", tight, "tight at rank two")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    concentrated()
    dense()
    cancellations()
    anchor()
