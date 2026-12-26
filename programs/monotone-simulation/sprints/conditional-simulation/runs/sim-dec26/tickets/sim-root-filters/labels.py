"""Finite incidence and positive-gate controls for labels.md."""
from itertools import combinations, combinations_with_replacement, product


def binary_lift():
    # Choose three base sets, one surviving value in each. A hidden bit
    # splits four actual rows in any way. Include all 16 bits together.
    triples = pairs = 0
    for base in product(range(1, 16), repeat=3):
        if not all(a & b for a, b in combinations(base, 2)):
            continue
        splits = [[t for t in (mask, 15 ^ mask) if all(t & a for a in base)]
                  for mask in range(16)]
        assert all(splits)
        for t in (*base, *set().union(*splits)):
            for split in splits:
                assert any(t & s for s in split)
                pairs += 1
        triples += 1
    print("binary base triples, membership checks", triples, pairs)


def three_bits():
    # One universal base value, cutoff 1, three hidden bits.
    # Count 0, 1 or 2 distinct terminals of each pattern.
    # A second copy of the same row with the same terminal cannot help.
    masks = range(8)
    cells = [[sum(1 << row for row in masks if row >> j & 1 == bit)
              for bit in (0, 1)] for j in range(3)]
    families = []
    for selection in product((1, 2, 3), repeat=3):
        bags = [[t for i, t in enumerate(pair) if choice >> i & 1]
                for pair, choice in zip(cells, selection)]
        families.append([{a & b for b in dest}
                         for src in bags for a in src for dest in bags])
    worst = examples = 0
    for counts in product(range(3), repeat=8):
        abundant = {mask for mask in range(256)
                    if sum(c for j, c in enumerate(counts) if mask >> j & 1) > 1}
        if not any(all(abundant & terms for terms in family) for family in families):
            worst = max(worst, sum(counts))
            examples += 1
    assert worst == 5
    print("three tags, tables, failures, largest failing count", 3**8, examples, worst)


def extremal():
    examples = 0
    for h in range(1, 13):
        for k in (1, 2, 5):
            if h == 1:
                rows = [(0,), (1,)] * k
                assert all(sum(row[0] == x for row in rows) == k for x in (0, 1))
                assert len(rows) == 2*k
            else:
                width = h-1
                rows = [(bit,)*width + (split,) for bit, split in product(range(2), repeat=2)]
                rows += [(1,)*j + (0,)*(width-j) + (0,) for j in range(1, width)]
                rows *= k
                assert len(rows) == (h+2)*k
                for split in (0, 1):
                    assert sum(r[0] == 0 and r[-1] == split for r in rows) == k
                    assert sum(r[-2] == 1 and r[-1] == split for r in rows) == k
                for j in range(width-1):
                    assert sum(r[j] == 1 and r[j+1] == 0 for r in rows) == k
            examples += 1
    print("sharp count examples", examples)


def tag_control():
    # Every pair of zero bits has a common singleton win. The ternary
    # tag identifying that win lacks a partner in the corresponding bit.
    rows = (1, 2, 4)
    assert all(any(not x & (i | j) for x in rows) for i, j in combinations(rows, 2))
    assert all(not any(w == x and not w & x for w in rows) for x in rows)


def gate_witnesses():
    # All 3-input, two-gate positive DAGs with sorted operand indices.
    # Enumerate each candidate nonzero parent label on each input.
    def choices(size):
        return [(op, a, b) for op in ("meet", "join")
                for a, b in combinations_with_replacement(range(size), 2)]

    dags = implications = cases = 0
    for gates in product(choices(3), choices(4)):
        full = []
        for x in product(range(2), repeat=3):
            tags = list(x)
            for op, a, b in gates:
                if op == "meet":
                    tags.append(int(bool(tags[a]) and bool(tags[b])))
                else:
                    tags.append(1 if tags[a] else 2 if tags[b] else 0)
            full.append(tags)
        wins = [row for row in full if row[-1]]
        for high in full:
            possible = [bool(i) for i in high[:3]]
            for j, (op, a, b) in enumerate(gates, start=3):
                supported = False
                for tag in {row[j] for row in wins} - {0}:
                    extended = [row for row in wins if row[j] == tag]
                    children = (a, b) if op == "meet" else ((a, b)[tag-1],)
                    for child in children:
                        assert all(row[child] for row in extended)
                        implications += 1
                    supported |= all(possible[child] for child in children)
                assert not supported or high[j]
                possible.append(supported)
            assert possible[-1] == bool(high[-1])
            cases += 1
        dags += 1
    print("positive DAGs, input checks, true-child checks", dags, cases, implications)


if __name__ == "__main__":
    binary_lift()
    three_bits()
    extremal()
    tag_control()
    gate_witnesses()
