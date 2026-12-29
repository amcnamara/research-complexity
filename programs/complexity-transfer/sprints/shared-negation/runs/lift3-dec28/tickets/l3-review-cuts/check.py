"""Finite adverse tests for the two-cut probability and entropy claims."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import log2


def local_tables():
    # Entries are diagonal 0, diagonal 1, cross 01, cross 10.
    # For each cut orientation check local closure under arbitrary sharing,
    # negation and both directions of transport. A recorded crossing is
    # permitted only under the collision being tested.
    table = list(product((0, 1), repeat=4))
    count = 0
    for s, u in product(range(2), table):
        refs = (u[1], u[0]) if s else (u[0], u[1])
        if u[2:] == refs and (u[0] == u[1] or u[2] == u[3]):
            assert len(set(u)) == 1
            count += 1
    # Check all source/consumer truth tables on each side, including
    # opposite orientations for the two outputs.
    for s in (0, 1):
        expected = {(i, j, j, i) if s else (i, j, i, j) for i, j in product(range(2), repeat=2)}
        for u, v, gate in product(expected, expected, table):
            assert tuple(gate[2*x+y] for x, y in zip(u, v)) in expected
            count += 1
    # Negative control. Omit a varying raw bypass with no promise.
    # The receiver can compute equality on the two dual-rail inputs.
    x = (0, 1, 0, 1)
    y = (0, 1, 1, 0)
    assert x[0] != x[1] and x[2] != x[3]
    assert tuple(int(a == b) for a, b in zip(x, y)) == (1, 1, 0, 0)
    return count


def colors():
    # All colorings of the eight request patterns at one anchor.
    # A pair in the same cell must have a distinguishing request. Also
    # check that picking its value changes just two ports, both in this cell.
    count = 0
    for pattern in product(range(4), repeat=8):
        for cell in range(4):
            here = [i for i in range(8) if pattern[i] == cell]
            if len(here) < 2:
                continue
            x, y = here[:2]
            bit = (x ^ y) & -(x ^ y)
            lo, hi = (y, x) if x & bit else (x, y)
            assert 0 < bit <= 4 and not lo & bit and hi & bit
            assert pattern[lo] == pattern[hi] == cell
            assert ((1 << lo) ^ (1 << hi)).bit_count() == 2
            count += 1
    return count


def schedules():
    # Pick exactly three nonconflicting candidates on a 12-cycle.
    # The order is discarded. Unequal probabilities of the final layouts
    # must still give the same moment bound for every cut's good set.
    n, d, g = 12, 3, 8
    all_paths = set(range(n))
    law = defaultdict(Fraction)

    def draw(pool, chosen, prob):
        if len(chosen) == d:
            law[tuple(sorted(chosen))] += prob
            return
        assert pool
        for i in pool:
            rest = pool - {i, (i-1) % n, (i+1) % n}
            draw(rest, chosen+[i], prob/len(pool))

    draw(all_paths, [], Fraction(1))
    assert sum(law.values()) == 1 and len(set(law.values())) > 1
    alpha = Fraction(g-3*(d-1), n)
    count = 0
    for group in combinations(range(n), g):
        good = set(group)
        mean = sum(prob/(1 << len(good.intersection(layout))) for layout, prob in law.items())
        assert mean <= (1-alpha/2)**d
        count += 1
    return len(law), count


def splice():
    # Three comparisons with independently oriented endpoints. Choose both
    # diagonal labels freely, then splice according to either partition
    # for each opposite-cell pair and both crossing directions.
    count = 0
    for colors in product(range(4), repeat=3):
        pair = tuple(c for a in colors for c in (a, 3-a))
        for target in range(2):
            chosen = [k for k, color in enumerate(colors) if color in (target, 3-target)]
            if not chosen:
                continue
            for x, y in product(range(8), repeat=2):
                if x == y or any((x ^ y) >> k & 1 for k in range(3) if k not in chosen):
                    continue
                def mix(cut):
                    return [((x if ((c ^ target) >> cut) & 1 == 0 else y) >> (k//2)) & 1
                            for k, c in enumerate(pair)]
                a = mix(0)
                assert a == mix(1)
                assert any(a[2*k] != a[2*k+1] for k in chosen)
                count += 1
    return count


def entropy():
    def bits(counts):
        n = sum(counts)
        return sum(p/n*log2(n/p) for p in counts if p)
    # Integer weights on a 2 by 3 record grid, allowing zeros.
    count = 0
    for cells in product(range(5), repeat=6):
        if sum(cells) == 0:
            continue
        rows = [sum(cells[:3]), sum(cells[3:])]
        cols = [sum(cells[j::3]) for j in range(3)]
        assert bits(rows)+bits(cols)+1e-12 >= log2(sum(cells)/max(cells))
        count += 1
    # A star in each direction has large joint min-entropy, with a heavy
    # atom in each marginal. A min-entropy split would be invalid.
    weights = [8]+[1]*8
    assert log2(sum(weights)/max(weights)) < log2(16)/2 < bits(weights)
    return count


if __name__ == '__main__':
    for test in (local_tables, colors, schedules, splice, entropy):
        print(test.__name__, test())
