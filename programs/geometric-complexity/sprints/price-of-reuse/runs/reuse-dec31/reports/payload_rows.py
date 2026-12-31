"""Exact small controls for retained physical supports, with no rank oracle."""
from fractions import Fraction
from itertools import combinations, product, permutations
from math import comb, prod


def minors(rows, indices):
    n = len(rows)
    for cols in combinations(indices, n):
        total = 0
        for p in permutations(range(n)):
            inv = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
            total += (-1)**inv * prod(row[cols[c]] for row, c in zip(rows, p))
        assert total
        yield cols


def coefficient(nodes, x, j):
    """Coefficient of degree j of the Lagrange polynomial for node x."""
    others = [y for y in nodes if y != x]
    return Fraction(sum(prod(-y for y in part)
                        for part in combinations(others, len(others)-j)),
                    prod(x-y for y in others))


def toy(m=4, k=2):
    count = m + k
    slots = range(count)
    nodes = list(range(1, count+1))
    price = [[v**j for v in nodes] for j in range(m)]
    kernel = [[(-1)**(g-r)*comb(m, g-r) if r <= g <= r+m else 0
               for g in slots] for r in range(k)]
    assert all(not sum(x*y for x, y in zip(a, b)) for a in price for b in kernel)
    assert len(list(minors(kernel, slots))) == comb(count, k)
    # Right inverse on the first m nodes. Remaining rows vanish.
    right = [[coefficient(nodes[:m], x, j) if x <= m else 0 for x in nodes]
             for j in range(m)]
    # Delta is the last data axis. Noise is in k disjoint pairs (2u,u).
    mixed = [[row for r in kernel for row in ([2000*y for y in r],
                                              [1000*y for y in r])]
             + [[-v for v in signal]] for signal in right]
    for i, a in enumerate(price):
        for j, grid in enumerate(mixed):
            values = [sum(x*y for x, y in zip(a, row)) for row in grid]
            assert values == [0]*(2*k) + [-int(i == j)]
    # Amplify every nonzero earlier subset, including those with cancellations.
    level = 500
    payloads = []
    propagated = 0
    for a in price:
        if payloads:
            prev = payloads[-1]
            constraints = []
            for mask, grid in product(range(1, 1 << count), mixed):
                chosen = [g for g in slots if mask >> g & 1]
                for row in grid:
                    past = sum(prev[g]*row[g] for g in chosen)
                    new = sum(a[g]*row[g] for g in chosen)
                    if past:
                        constraints.append((past, new))
            scale = 1 + max((level + abs(y)) // abs(x) for x, y in constraints)
            assert all(abs(scale*x + y) > level for x, y in constraints)
            propagated += len(constraints)
            a = [scale*x+y for x, y in zip(prev, a)]
        payloads.append(a)
    erasures = 0
    for j, a in enumerate(payloads):
        for g in slots:
            assert max(abs(a[g]*r[g]) for r in mixed[j]) > level
        for i in range(j):
            assert all(sum(payloads[i][g]*r[g] for g in slots) == 0
                       for r in mixed[j])
        # Each retained outside family has rank min(k, number outside)
        # after truncation, since the paired submatrix already does.
        for mask in range(1 << count):
            h = [g for g in slots if mask >> g & 1]
            rank = min(k, count-len(h))
            if rank == k:
                continue
            for remove in combinations(h, k-rank):
                keep = [g for g in h if g not in remove]
                assert len(keep) >= j+1
                assert list(minors(payloads[:j+1], keep))
                erasures += 1
    return propagated, erasures


def payments():
    cases = 0
    for m, k, b in product(range(1, 13), range(1, 9), range(1, 14)):
        width = m+k
        total = min(m*k, b*width)
        edges = [(s//k, s % width) for s in range(total)]
        assert len(set(edges)) == total
        assert all(sum(v == g for _, v in edges) <= b for g in range(width))
        cuts = [b*h + m*min(k, width-h) for h in range(width+1)]
        assert min(cuts) == total
        cases += 1
    return cases


if __name__ == '__main__':
    passed, deleted = toy()
    print('amplified coordinates', passed, 'erasures', deleted,
          'quota tests', payments())
