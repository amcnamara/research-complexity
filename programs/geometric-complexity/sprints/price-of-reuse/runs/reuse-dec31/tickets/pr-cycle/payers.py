"""Replay the column translation and exact switch payments in payers.md."""
from itertools import product

from switches import Layout, add, cost, pair, word


def subsets(k):
    return [frozenset(i for i in range(k) if v >> i & 1) for v in range(1 << k)]


def positions(layout, h, j):
    ell = layout.u + layout.r * h
    return ell, {(ell,): 1, pair(ell, layout.payload[j]): 1}


def check_columns(layout, masks, probes, steps):
    reads = {(h, x): list(layout.prices(x, h)) for h in range(layout.t) for x in masks}
    cases = 0
    for branch in product(masks, repeat=layout.t):
        for h, end in enumerate(branch):
            for data in probes:
                if end & data:
                    continue
                earlier = {layout.u + g * layout.r + k
                           for g in range(h) for k in range(layout.r)
                           if len(branch[g] & data) >> k & 1}
                for j in steps:
                    ell, unit = positions(layout, h, j)
                    on = data | earlier | {layout.payload[j]}
                    target = word(on | {ell})
                    old = word(on)
                    moves = {pair(ell, v): 1 for v in data | earlier}
                    assert add((1, old), (1, unit), (1, moves)) == target
                    # Negative parameter 7 permits each unit data move at this end.
                    assert all((7 if i not in end else 0) >= 1 for i in data)
                    for g in range(h + 1):
                        for k, w in enumerate(reads[g, branch[g]]):
                            assert cost(w, old) == cost(w, moves) == 0
                            expected = int(g == h and k in (j, layout.m))
                            assert cost(w, unit) == cost(w, target) == expected
                    for start in masks:
                        if len(start & data) != 1:
                            continue
                        i, = start & data
                        w = reads[h, start][j]
                        assert cost(w, target) == 0
                        assert cost(w, {pair(ell, i): -7}) == 7
                        assert cost(w, unit) == 1
                    cases += 1
    return cases


def directed_table(layout):
    # Point base. Use a multiplier of two between all readings.
    all_data = frozenset(range(layout.d))
    rows, cols = [], []
    for h, i in product(range(layout.t), range(layout.d)):
        start = [all_data] * h + [{i}]
        end = [all_data] * layout.t
        end[h] = all_data - {i}
        w = {}
        weights = [0] * (h + 1)
        for g, mask in enumerate(start):
            for j, raw in enumerate(layout.prices(mask, g)):
                w = add((2, w), (1, raw))
                weights = [v * 2 for v in weights]
                weights[g] += 2 if j == layout.m else 1
                if g == h:
                    break
        rows.append((w, start, weights))
        cols.append((end, {pair(layout.u + layout.r * h, i): -7}))
    for a, (w, start, weights) in enumerate(rows):
        for b, (end, col) in enumerate(cols):
            expected = 7 * sum(c * len(mask - end[g])
                               for g, (mask, c) in enumerate(zip(start, weights)))
            assert cost(w, col) == expected
            if a <= b:
                assert expected == (7 if a == b else 0)
    return len(rows) ** 2


def matching(d):
    full = (1 << d) - 1
    used = {1 << i for i in range(d)} | {full ^ (1 << i) for i in range(d)}
    count = (1 << (d - 3)) // d
    for i in range(d):
        got = 0
        for y in range(1 << d):
            x = y | (1 << i)
            if x == y or x in used or y in used:
                continue
            used.update((x, y))
            got += 1
            if got == count:
                break
        assert got == count
    assert len(used) == 2 * d * (1 + count)
    return d * count


if __name__ == "__main__":
    small = Layout(18)
    print("three active data bits, all masks/words/steps:",
          check_columns(small, subsets(3), subsets(3), range(small.m)))
    large = Layout(48)
    masks = [frozenset(), frozenset({0}), frozenset(range(11)), frozenset(range(16))]
    print("three stages, multi-bit prior counts:",
          check_columns(large, masks, masks, (0, large.m - 1)))
    print("exact crosses at multiplier two:", directed_table(large))
    print("disjoint directed edges beyond the singleton tests:", matching(16))
