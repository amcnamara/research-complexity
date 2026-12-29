"""Small graph tests for the cut spectrum and invertible linear change of leaves."""
from itertools import combinations


def parity(x):
    return x.bit_count() & 1


def quadratic(edges, x):
    return sum((x >> i & 1) * (x >> j & 1) for i, j in edges) & 1


def paired(n, edges):
    """Return the rows of y=Lx, disjoint products, and linear term in y."""
    rows = [1 << i for i in range(n)]
    residual = set(edges)
    pairs = []
    linear = 0
    while residual:
        i, j = min(residual)
        pairs.append((i, j))
        residual.remove((i, j))
        left, right = [], []
        for a, b in list(residual):
            if i in (a, b):
                left.append(a ^ b ^ i)
            elif j in (a, b):
                right.append(a ^ b ^ j)
            else:
                continue
            residual.remove((a, b))
        # xi xj + xi L + xj M = (xi + M)(xj + L) + LM.
        for pivot, others in [(i, right), (j, left)]:
            for a in others:
                rows[pivot] ^= 1 << a
                if linear >> pivot & 1:
                    linear ^= 1 << a
        for a in left:
            for b in right:
                if a == b:
                    linear ^= 1 << a
                else:
                    residual.symmetric_difference_update({(min(a, b), max(a, b))})
    return rows, pairs, linear


def submasks(mask):
    x = mask
    while x:
        yield x
        x = (x - 1) & mask
    yield 0


def spectrum(n, edges, signs, a):
    b = (1 << n) - 1 - a
    # Span cardinality of the binary adjacency rows crossing the partition.
    span = {0}
    for i in range(n):
        if a >> i & 1:
            neighbours = sum(1 << (i ^ j ^ k) for j, k in edges if i in (j, k))
            span |= {x ^ (neighbours & b) for x in span}
    # Independent test from truth table entries, quotienting rows by sign.
    rows = [tuple(signs[x] * signs[x | y] for y in submasks(b)) for x in submasks(a)]
    distinct = set(rows)
    assert len(distinct) == len(span)
    assert all(rows.count(r) * len(span) == len(rows) for r in distinct)
    assert all(sum(x*y for x, y in zip(r, s)) == 0 for r, s in combinations(distinct, 2))


def test(n, edges):
    maps, pairs, linear = paired(n, edges)
    assert len({i for pair in pairs for i in pair}) == 2 * len(pairs)
    signs, seen = [], set()
    for x in range(1 << n):
        y = sum(parity(row & x) << i for i, row in enumerate(maps))
        seen.add(y)
        h = quadratic(edges, x)
        assert h == quadratic(pairs, y) ^ parity(linear & y)
        signs.append(1 - 2*h)
    assert len(seen) == 1 << n
    for a in range(1, 1 << (n-1)):
        spectrum(n, edges, signs, a)


if __name__ == '__main__':
    n = 5
    possible = list(combinations(range(n), 2))
    for mask in range(1 << len(possible)):
        test(n, [e for i, e in enumerate(possible) if mask >> i & 1])
    print('1024 graphs, 32768 linear-change tests, 15360 cut spectra')
