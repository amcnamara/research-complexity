"""Port concentration, repeated incidences, and joint independence tests."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def six_wires():
    # All possible multiplicity vectors for one or two positions on four rows.
    counts = [c for c in product(range(7), repeat=4) if sum(c) == 6]
    before = 0
    for width in (1, 2):
        for pattern in product(counts, repeat=width):
            for col in zip(*pattern):
                if sum(col) == 1:
                    assert sum(z % 2 for z in col) == 1
                    before += 1
    assert Fraction(216*3**4, 256**2) < Fraction(1, 3)
    assert Fraction(3**5 * 8**4, 128**3) == Fraction(243, 512)
    print("incidence patterns, single-wire witnesses", len(counts)+len(counts)**2, before)


def concentrated():
    # Path A--B--C, C empty. A and B use port 0 on their common edge.
    # The bad layout reserves half of each row exclusively for port 1.
    n, d, p = 3, 2, 2
    k = 4*n*d
    all_cells = (1 << k)-1
    port0 = (1 << (k//2))-1
    port1 = all_cells ^ port0
    a = (all_cells, 0, 0)
    b = (0, port1, port1)

    def f(x):
        return x & 1

    def trial(second, shared):
        count, upper, lower = [], [], []
        for block in (a, second):
            count.append(sum(cell.bit_count() for cell in block))
            upper.append(sum(1 << i for i, row in enumerate(block) if row))
            lower.append(sum(1 << i for i, row in enumerate(block) if row == all_cells))
        high = sum(count) >= k*p
        first = any(f(x) and x.bit_count() >= p for x in upper)
        assert not first
        # All observed symbols report zeros. Without a report from B,
        # neither sign after the port XOR is present, so both f and
        # containment failure have zero true wire.
        reports = any(row & (all_cells if shared else port0) for row in second)
        mismatch = reports and any(upper)
        override = first or (min(count) >= k and mismatch)
        return override if high else any(map(f, lower))

    assert sum(row.bit_count() for row in a+b) == k*p
    assert trial((0, 0, 0), False) and not trial(b, False)
    assert trial(b, True)
    print("unshared port loses the accepting value at weight", k*p)


def factors(law, subset):
    joint = Counter()
    margins = [Counter() for _ in subset]
    for draw, weight in law.items():
        key = tuple(draw[i] for i in subset)
        joint[key] += weight
        for x, m in zip(key, margins):
            m[x] += weight
    total = law.total()
    return all(joint[key] * total**(len(subset)-1) ==
               prod(m[x] for x, m in zip(key, margins))
               for key in product(*margins))


def star(dependent):
    # n=2, d=3, k=24, letter length 1024. Use the 12 message bits
    # followed by zeros, and read all 24 code positions in every cell,
    # repeating a fixed zero position to pad the rest. Store each word
    # losslessly as the data and the nonempty rows' common letter.
    masses = {0: 1, 1: 2, 2: 4}  # biased rejections of AND
    law = Counter()
    individual = [Counter() for _ in range(4)]
    labels = list(product(range(16), repeat=3))
    if dependent:
        labels = [(u, v, u ^ v) for u, v in product(range(16), repeat=2)]
    for center, x, y, z in product(masses, repeat=4):
        weight = prod(masses[v] for v in (center, x, y, z))
        for r in labels:
            ports = r[0] + 16*r[1] + 256*r[2]
            individual[0][center, ports] += weight
            leaves = []
            for i, leaf in enumerate((x, y, z)):
                letter = r[i] ^ (center + 4*leaf)
                individual[i+1][leaf, letter] += weight
                leaves.append((leaf, letter if leaf else None))
                # For an empty row pair the check cannot be enabled.
                # Otherwise both ports recover exactly and the join
                # has false data with both containments satisfied.
                if center and leaf:
                    pair = ((ports >> (4*i)) & 15) ^ letter
                    assert (pair & 3, pair >> 2) == (center, leaf)
                    assert (pair & 3) != 3 and (pair >> 2) != 3
            law[tuple(leaves)] += weight
    assert law.total() == 7**4 * len(labels)
    assert all(factors(table, (0, 1)) for table in individual)
    assert all(factors(law, ij) for ij in combinations(range(3), 2))
    mutual = factors(law, (0, 1, 2))
    assert mutual == (not dependent)
    print("star outcomes, distinct leaf triples, mutual independence",
          3**4 * len(labels), len(law), mutual)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions")
    six_wires()
    concentrated()
    star(False)
    star(True)
