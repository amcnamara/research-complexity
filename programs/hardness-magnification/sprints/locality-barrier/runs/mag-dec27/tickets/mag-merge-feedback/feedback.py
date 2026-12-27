"""Finite checks for feedback.md on prescribed small input sets."""
from itertools import combinations, product
from math import comb


def walks():
    # Three untouched bits x, two registers y and u, and an unused bit.
    # A bitmask represents all 32 settings of x, y and u.
    domain = range(32)
    acc = sum(1 << i for i in domain if i & 2)
    work = sum(1 << i for i in domain if i & 1)
    bits = [sum(1 << i for i in domain if i & (4 << j)) for j in range(3)]
    rules = [("begin", acc | work, 1), ("flip", (1 << 32) - 1 - work, 0),
             ("one", (1 << 32) - 1, 0)]
    rules += [(("and", j), work & x, 0) for j, x in enumerate(bits)]
    rules += [(("or", j), work | x, 0) for j, x in enumerate(bits)]
    maps = {name: [(i & ~(1 << slot)) | (((port >> i) & 1) << slot)
                   for i in domain] for name, port, slot in rules}
    steps = endpoints = 0
    for mask in range(1, 256):
        guard = sum(1 << i for i in domain if mask >> (i >> 2) & 1)
        background = bits[0] & ~guard
        support = [i for i in range(8) if mask >> i & 1]
        seen = set()
        for values in product((0, 1), repeat=len(support)):
            word = background | (guard & acc)
            for x, value in zip(support, values):
                if not value:
                    continue
                instructions = ["begin"]
                for j in range(3):
                    if x >> j & 1:
                        instructions.append(("and", j))
                    else:
                        instructions.extend(("flip", ("or", j), "flip"))
                instructions.append("one")
                for op in instructions:
                    word = sum(((word >> src) & 1) << i
                               for i, src in enumerate(maps[op]))
                    assert word & ~guard == background
                    steps += 1
            expected = background | (guard & acc)
            for x, value in zip(support, values):
                if value:
                    expected |= 15 << (4 * x)
            assert word == expected
            seen.add(word)
            endpoints += 1
        assert len(seen) == 1 << len(support)
    print("masks, endpoints, substitutions", 255, endpoints, steps)


def erasures():
    h = 6
    masks = [sum(1 << i for i in combination)
             for combination in combinations(range(h), 3)]
    count = 0
    # XOR all prefixes with p to reduce the location test to p = 0.
    for q in range(h - 2):
        for pins in combinations(range(1, 1 << h), q):
            assert any(len({x & ~mask for x in (0,) + pins}) == q + 1
                       for mask in masks)
            count += 1
    assert count == sum(comb(63, i) for i in range(4))
    # Prescribed ones at the unit prefixes conflict with a zero target row.
    assert all(any((1 << i) & ~m == 0 for i in range(h)) for m in masks)
    print("sets with valid erasures", count)


def averages():
    # The fixed coordinates index 16 groups of 16 points.
    trials = 0
    support = [0, 2, 3, 7, 8, 11, 14]
    for bad in range(1 << 16):
        counts = [sum((bad >> (x ^ shift)) & 1 for x in support)
                  for shift in range(16)]
        assert sum(counts) == bad.bit_count() * len(support)
        assert 16 * min(counts) <= len(support) * bad.bit_count()
        trials += 1
    print("translation averages", trials)


def protocols():
    # Local width four, outside width five. Test all sets of one to three
    # pins and all nonzero labels, with the same membership on all rows
    # of the recoded family throughout the prescribed cylinder.
    eligible = [0, 1, 2, 4, 8]
    trials = pairs = mixed = 0
    for q in range(1, 4):
        for pins in combinations(range(5), q):
            mask = sum(1 << i for i in pins)
            for labeling in range(1, 32):
                if labeling & ~mask:
                    continue
                J = {z for z in range(32) if z & mask == labeling}
                for r in (2, len(eligible)):
                    chosen = set(eligible[-r:])
                    representative = min(chosen)

                    def decision(x, z):
                        if z == 0:
                            return x in eligible
                        if x in chosen and z in J:
                            return False
                        return (x + 2 * z) % 7 < 2

                    cells = {}
                    for x, z in product(range(16), range(32)):
                        flag = z == 0 or z in J
                        recoded = representative if flag and x in chosen else x
                        assert decision(recoded, z) == decision(x, z)
                        cells.setdefault((flag, recoded), set()).add((x, z))
                        pairs += 1
                    for inputs in cells.values():
                        rows = {a for a, _ in inputs}
                        cols = {z for _, z in inputs}
                        assert inputs == set(product(rows, cols))
                        assert all(len({decision(a, z) for a in rows}) == 1
                                   for z in cols)
                        if q >= 2:
                            assert any({z for z in range(32) if z & mask == v} <= cols
                                       for v in range(32) if not v & ~mask)
                    shared = cells[True, representative]
                    assert shared == set(product(chosen, J | {0}))
                    assert {decision(x, z) for x, z in shared} == {False, True}
                    mixed += q >= 2
                    trials += 1
    print("protocols, input pairs, mixed traces with full cylinder check",
          trials, pairs, mixed)


if __name__ == "__main__":
    walks()
    erasures()
    averages()
    protocols()
