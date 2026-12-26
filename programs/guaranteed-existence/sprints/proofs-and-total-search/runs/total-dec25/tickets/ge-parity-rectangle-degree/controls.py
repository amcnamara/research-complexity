"""Post-comparison tests of (20)–(22) and the independent leaf count."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb

from check import leaves, nested, subsets


def coefficient():
    # Group the full finite difference in (20) by the two Hamming weights.
    for n in range(2, 65):
        value = sum(
            Fraction((-1)**(u+v)*comb(n, u)*comb(n-2, v), 1+(u == n)+v)
            for u in range(n+1) for v in range(n-1)
        )
        assert value == Fraction((-1)**(n-1), n)
    print("reciprocal difference through 64 passed")


def counts():
    for n in range(1, 9):
        by_row = 1 + sum((q+1)*comb(q+n-1, q+1) for q in range(n))
        assert 2*by_row == 2+(n-1)*comb(2*n, n) == sum(1 for _ in leaves(n))
    print("unit list lengths through 8 passed")


def edge(n, a, b):
    """Each row vertex has label below n and each column has label at least n."""
    i, j = sorted((a, b))
    assert 0 <= i < n <= j < 2*n
    return 1 << (n*i+j-n)


def singles(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def oriented(n, cycle):
    pos = neg = 0
    for a, b in zip(cycle, cycle[1:]+cycle[:1]):
        if a < n:
            pos |= edge(n, a, b)
        else:
            neg |= edge(n, a, b)
    return pos, neg


def circuits(n):
    cycles = {}
    for k in range(2, n+1):
        for rows in permutations(range(n), k):
            if min(rows) != rows[0]:
                continue
            for cols in permutations(range(n, 2*n), k):
                if cols[0] > cols[-1]:
                    continue
                path = sum(zip(rows, cols), ())
                pos, neg = oriented(n, path)
                assert pos | neg not in cycles and pos & neg == 0
                cycles[pos | neg] = path
    return cycles


def relation(n, path):
    pos, neg = oriented(n, path)
    C = pos | neg
    coeff = Counter()
    for x in subsets(neg):
        coeff[pos | x] += (-1)**x.bit_count()
    for x in subsets(pos):
        coeff[neg | x] -= (-1)**x.bit_count()
    assert coeff[C] == 0
    assert all(abs(coeff[C ^ b]) == 1 for b in singles(C))
    # Other terms have lost at least two edges of C.
    assert all(abs(v) == 1 for mask, v in coeff.items() if mask != C)


def chord_test(n, path):
    # New cells along the longest branch of the pivot split. Every earlier
    # stop fixes the same prefix with the last answer reversed.
    pos, neg = oriented(n, path)
    used = pos | neg
    added = 0
    for t in range(3, len(path)-1, 2):
        chord = edge(n, path[0], path[t])
        assert not chord & (used | added)
        p, z = oriented(n, (path[0],)+path[t-2:t+1])
        assert (p | z).bit_count() == 4
        assert (p | z) & chord and not ((p | z) & ~(used | added | chord))
        assert not ((p & neg) | (z & pos))
        if path[0] < n:
            assert z & chord
            pos |= chord
        else:
            assert p & chord
            neg |= chord
        added |= chord
    p, z = oriented(n, (path[0],)+path[-3:])
    assert p & pos == p and z & neg == z
    assert added.bit_count() == len(path)//2-2
    return added


def weight(mask):
    return sum(b.bit_length() for b in singles(mask))


def joins(n, F, decreasing=True):
    # The full difference on the join bits can see another degree-|F|
    # monomial only if exactly one edge is taken from each of these cuts.
    comp = [{i} for i in range(2*n)]
    for b in sorted(singles(F), reverse=decreasing):
        i, j = divmod(b.bit_length()-1, n)
        left, right = comp[i], comp[n+j]
        assert left.isdisjoint(right)
        yield tuple(edge(n, x, y) for x in left for y in right if (x < n) != (y < n))
        for x in left | right:
            comp[x] = left | right


def check_graphs(n):
    cycles = circuits(n)
    stars = [sum(edge(n, r, c) for c in range(n, 2*n)) for r in range(n)]
    stars += [sum(edge(n, r, c) for r in range(n)) for c in range(n, 2*n)]
    broken = {C: C ^ (C & -C) for C in cycles}
    for C, vertices in cycles.items():
        relation(n, vertices)
        for path in (vertices, vertices[::-1]):
            for r, pivot in enumerate(path):
                added = chord_test(n, path[r:]+path[:r])
                assert not added & ~stars[pivot]
                assert not added & C
    universe = range(1 << (n*n))
    forests = {F for F in universe if all(F & C != C for C in cycles)}
    basis = {F for F in forests if all(F & B != B for B in broken.values())}
    assert len(basis) == sum(nested(n, x) for x in universe)
    peak = cases = pivot_cases = 0
    for F in forests:
        d = F.bit_count()
        assert d <= 2*n-1
        for C, B in broken.items():
            if F & B != B:
                continue
            cases += 1
            H = F | C
            assert H.bit_count() == d+1
            for b in singles(B):
                alt = H ^ b
                assert alt.bit_count() == d and weight(alt) < weight(F)
            # No chord of C already belongs to F, as it would close a cycle in F.
            added = chord_test(n, cycles[C])
            assert not added & H
            charge = (H | added).bit_count()
            assert charge <= 3*n-2
            peak = max(peak, charge)
        for v, star in enumerate(stars):
            if star & F:
                continue
            support = star | F
            assert support.bit_count() <= 3*n-2
            for C, chain in cycles.items():
                if support & C == C:
                    pivot_cases += 1
                    assert v in chain
                    # All potential chords for pivot v belong to this same star.
    if n >= 2:
        assert peak == 3*n-2
    for F in basis:
        others = {sum(G) for G in product(*joins(n, F))} & basis
        assert others == {F}
    if n == 2:
        # Edge order (0,1,2,3). Increasing joins leave two survivors.
        assert {sum(G) for G in product(*joins(2, 7, False))} & basis == {7, 11}
    if n == 3:
        # Choosing a pivot away from the designated row can waste one cell.
        cycle = (0, 3, 1, 4, 2, 5)
        p, z = oriented(n, cycle)
        support = p | z | stars[0]
        assert support & ~stars[0] in forests
        assert (support | chord_test(n, cycle)).bit_count() == 7
        assert (support | chord_test(n, cycle[2:]+cycle[:2])).bit_count() == 8
    print("square", n, "cycles", len(cycles), "forests", len(forests), "basis", len(basis),
          "star cycles", pivot_cases, "replacements", cases, "peak", peak)


if __name__ == "__main__":
    coefficient()
    counts()
    for side in range(1, 5):
        check_graphs(side)
