"""Exact local checks of the bin charges and the projected prefix codes.

Only checks the designated faces in the proof. No circuit search.
Run in the ticket directory with python3 -B bins.py.
"""
from itertools import combinations, product
from math import prod


def edge(i, j):
    return (min(i, j), max(i, j))


def check_row(later, weight, labels, bins):
    """All weights are even. Test every candidate payload subset."""
    prefixes = [frozenset(j for j in later if labels[j] <= t)
                for t in range(-1, bins)]
    expected = set(prefixes)
    charge = {
        j: sum(weight[edge(j, k)] * (2 if labels[k] < labels[j] else 1) // 2
               for k in later if k != j and labels[k] <= labels[j])
        for j in later
    }
    for j in later:
        assert sum(j in s for s in prefixes) == bins - labels[j]
    for size in range(len(later) + 1):
        for subset in combinations(later, size):
            value = sum(weight[pair] for pair in combinations(subset, 2))
            value -= sum(charge[j] for j in subset)
            assert value <= 0 and (value == 0) == (frozenset(subset) in expected)
    return charge, prefixes


def variable_pairs(blocks, bins):
    rows = [(r, i, sum(blocks[r + 1:], ())) for r, block in enumerate(blocks) for i in block]
    positions = {i: r for r, block in enumerate(blocks) for i in block}
    cross = [(i, j) for _, i, later in rows for j in later]
    assert len(set(cross)) == len(cross)
    assert len(cross) == sum(len(u) * len(v) for u, v in combinations(blocks, 2))
    codes = set()
    for assignment in product(range(bins), repeat=len(cross)):
        table = dict(zip(cross, assignment))
        # Permit exact half charges at every stage of backward induction.
        weight = {e: 2 ** len(blocks) for block in blocks for e in combinations(block, 2)}
        vectors = [dict.fromkeys(cross, 0) for _ in blocks]
        for r, i, later in reversed(rows):
            labels = {j: table[i, j] for j in later}
            assert all(weight[e] % 2 == 0 for e in combinations(later, 2))
            charge, prefixes = check_row(later, weight, labels, bins)
            base = 2 ** len(blocks) + sum(weight[e] for e in combinations(later, 2))
            for j in later:
                weight[i, j] = base - charge[j]
                assert weight[i, j] > 0
            # Sum prefix vectors minus the empty payload vector. Cross pairs of data
            # bits vanish at the empty payload. Later blocks may be contaminated.
            for payload in prefixes:
                chosen = payload | {i}
                for pair in cross:
                    if set(pair) <= chosen:
                        vectors[r][pair] += 1
        for r, values in enumerate(vectors):
            assert all(v == 0 for (i, j), v in values.items() if positions[i] < r)
        code = tuple(vectors[positions[i]][i, j] for i, j in cross)
        assert code == tuple(bins - bit for bit in assignment)
        codes.add(code)
    assert len(codes) == bins ** len(cross)
    return len(codes), sum(2 ** len(later) for _, _, later in rows) * len(codes)


def fixed_pairs(n, k, bins):
    pairs = {e: 2 * (r + 1) for r, e in enumerate(combinations(range(n), 2))}
    words = list(product(range(bins), repeat=n))
    for row in words:
        check_row(tuple(range(n)), pairs, dict(enumerate(row)), bins)
    # Independent single-split rows form a Cartesian product. A sufficiently
    # negative common split-pair price excludes every multisplit competitor.
    return prod(len(words) for _ in range(k)), len(words) * 2 ** n


if __name__ == "__main__":
    print("variable J (tables, subset checks)", variable_pairs(((0, 1), (2, 3), (4, 5)), 2))
    print("fixed J (tables by product, subset checks)", fixed_pairs(4, 2, 3))
