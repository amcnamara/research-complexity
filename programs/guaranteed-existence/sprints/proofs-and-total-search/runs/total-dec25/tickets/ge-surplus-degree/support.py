"""Row exchange, residual matching and two normalization controls."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def matching(graph, deleted):
    # Maximum cardinality by listing possible occupied sets for successive holes.
    states = {0}
    for neighbors in graph:
        states = states | {used | (1 << i) for used in states for i in neighbors
                           if i not in deleted and not (used >> i & 1)}
    return max(used.bit_count() for used in states)


def audit(graph, m, h):
    rows = frozenset(range(m))
    r = len(graph)
    counts = {}
    for a in combinations(rows, h):
        deleted = frozenset(a)
        deficiency = r-matching(graph, deleted)
        isolated = sum(neighbors <= deleted for neighbors in graph)
        assert deficiency >= isolated
        counts[deleted] = (deficiency, isolated)
    isolated_sum = sum(comb(m-len(neighbors), h-len(neighbors))
                       for neighbors in graph if len(neighbors) <= h)
    assert sum(v[1] for v in counts.values()) == isolated_sum
    jump = 0
    for deleted, (old, isolated) in counts.items():
        for i, j in product(deleted, rows-deleted):
            new, other = counts[(deleted-{i}) | {j}]
            assert abs(new-old) <= 1
            jump = max(jump, abs(other-isolated))
    return jump, sum(v[0] == 0 for v in counts.values()), len(counts)


def projector(n, m):
    # Row weights give lower price. Patterns use -1 for a free literal.
    patterns = list(product((-1, 0, 1), repeat=n))
    row = list(product(range(2), repeat=n))
    w = {x: (-1 if not any(x) else Q(2, n) if sum(x) == 1 else 0) for x in row}
    for mask in patterns:
        v = sum(c for x, c in w.items() if all(a in (-1, b) for a, b in zip(mask, x)))
        assert abs(v) <= 1
    assert sum(w.values()) == 1
    assert sum(c for x, c in w.items() if any(x)) == 2
    assert sum(prod(w[x] for x in arr) for arr in product(row, repeat=m)
               if all(map(any, arr))) == 2**m
    defect = 0
    for arr in product(row, repeat=m):
        empty = sum(not any(x) for x in arr)
        f = int(all(map(any, arr)))
        assert f == prod(int(any(x)) for x in arr)
        if empty <= 1:
            assert 1-empty == f
        else:
            assert 1-empty != f
            defect += 1
        cols = list(zip(*arr))
        excess = lambda lines: sum(max(sum(x)-1, 0) for x in lines)
        z = sum(not any(x) for x in cols)
        assert excess(cols)+empty-excess(arr) == m-n+z
        if not z:
            assert Q(excess(cols)+empty-excess(arr), m-n) == 1
    assert defect > 0
    print(f"m={m} n={n} row masks={len(patterns)} price={2**m} "
          f"multiple-empty failures={defect}")


if __name__ == "__main__":
    subsets = [frozenset(i for i in range(8) if word >> i & 1) for word in range(256)]
    count = 0
    for graph in combinations_with_replacement(subsets, 2):
        audit(graph, 8, 2)
        count += 1
    print(f"checked {count} two-hole graphs up to swapping holes")
    for name, graph in (("hub", [{0}]*3), ("disjoint", [{0, 1}, {2, 3}, {4, 5}]),
                        ("overlap", [{0, 1}, {0, 2}, {0, 3}])):
        jump, ok, total = audit(graph, 12, 3)
        if name == "hub":
            assert jump == 3
        print(f"{name} isolated jump={jump} full matchings possible on {ok}/{total} deletions")
    projector(2, 4)
    projector(3, 6)
