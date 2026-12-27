"""Finite checks for the two-size restriction in stock.md (standard library)."""
from collections import Counter
from itertools import product

# Two disjoint cycles, joined by a link that must be padded identically.
blocks = (range(4), range(4, 8))
cycles = tuple(tuple((i, b + (i-b+1) % 4) for i in block)
               for block, b in zip(blocks, (0, 4)))
link = (0, 4)
edges = cycles[0] + cycles[1] + (link,)
star = {i: tuple(e for e in edges if i in e) for i in range(8)}
tuples = [(i, a) for i, es in star.items() for a in product(range(2), repeat=len(es))]


def padding():
    # Any one of the 16 patterns could be the chosen coefficients on one
    # degree-two socket. Its parity controls the extra edge total.
    checks = Counter()
    for a, b in product(range(16), repeat=2):
        for j in (0, 1):
            s = a.bit_count() % 2
            t = b.bit_count() % 2
            left = (s, 0)
            right = (t, 0) if j == 0 else (0, t)
            if s == t == 1:
                assert (left == right) == (j == 0)
                checks["opposite pads" if j else "common pad"] += 1
    return checks


def blocks_test():
    checks = Counter()
    for bits in product(range(2), repeat=8):
        x = dict(zip(edges, bits + (0,)))
        chosen = {(i, tuple(x[e] for e in star[i])) for i in star}
        assert len(chosen) == 8
        for e in edges:
            chosen_addresses = [a[star[i].index(e)] for i, a in chosen if i in e]
            assert chosen_addresses == [x[e], x[e]]
        checks["two positives"] += 1
    # An active column gives a linear consequence on EVERY allowed coefficient
    # in the ambient system. No equation of the opposite block is needed.
    for active, block in enumerate(blocks):
        for charge in product(range(2), repeat=4):
            if sum(charge) % 2 == 0:
                continue
            c = dict(zip(block, charge))
            for bits in product(range(2), repeat=8):
                table = dict(zip(product(cycles[active], range(2)), bits))
                rhs = sum(c.values()) % 2
                assert rhs == 1
                for i, a in tuples:
                    pairs = list(zip(star[i], a))
                    cells = sum(table.get(pair, 0) for pair in pairs) % 2
                    padded = (link, 1) not in pairs
                    enabled = i not in c or (padded and c[i] == cells)
                    # Coefficient in the sum of active socket and edge checks.
                    coeff = (c.get(i, 0) + cells) % 2
                    if enabled:
                        assert coeff == 0
                    checks["tuple coefficients"] += 1
                checks["odd certificates"] += 1
    return checks


def trim():
    # At degree four a ternary sum has one spare bit required to be zero.
    # Parent is bit zero, so 6 is the unique double-child pattern.
    checks = Counter()
    for low in (2, 3, 4):
        full = {0, 3, 5, 6}
        keep = full - {6} if low == 2 else full
        assert low <= len(keep) <= low+1
        for pattern in full:
            assert (pattern in keep) == (low > 2 or pattern != 6)
            checks["sums"] += 1
        for spare_count in (1, 2, 3):
            mask = ((1 << spare_count)-1) << 1
            even = {a for a in range(16) if (a & mask).bit_count() % 2 == 0}
            off = set(sorted(a for a in even if a % 2 == 0)[:low])
            on = off | {1}
            assert 0 in off and on <= even and len(off) == low and len(on) == low+1
            assert on ^ off == {1}
            checks["nested input rows"] += 1
    return checks


if __name__ == "__main__":
    print(dict(padding() + blocks_test() + trim()))

    # The sum triangle extends all four even external triples. Both possible
    # external multipliers give a nonzero local mask after the spare check.
    patterns = {(0, 0, 0), (1, 1, 0), (1, 0, 1)}
    for extra in (set(), {(0, 1, 1)}):
        allowed = patterns | extra
        for a, b, c in product(range(2), repeat=3):
            realizations = [(x, y, z) for x, y, z in product(range(2), repeat=3)
                            if {(a, x, z), (b, x, y), (c, y, z)} <= allowed]
            assert bool(realizations) == ((a+b+c) % 2 == 0)
        for multiplier in (0, 1):
            mask = 8 | (7 * multiplier)
            assert all((mask & (a + 2*b + 4*c)).bit_count() % 2 == 0 for a, b, c in allowed)
    print("sum triangles: both sizes and both multipliers passed")
