"""Build binary gates for every cut and decision and replay the selector over whole cubes."""

from functools import cache
from math import comb
from bank import Bank, select


def sorted_bits(g, wires):
    def merge(x, y):
        if len(x) == 1:
            return [g.join(*x, *y), g.meet(*x, *y)]
        first = merge(x[::2], y[::2])
        second = merge(x[1::2], y[1::2])
        out = [first[0]]
        for u, v in zip(first[1:], second[:-1]):
            out.extend([g.join(u, v), g.meet(u, v)])
        return out + [second[-1]]

    def sort(x):
        h = len(x) // 2
        return merge(sort(x[:h]), sort(x[h:])) if h else x

    n = len(wires)
    return sort(wires + [0] * ((1 << (n - 1).bit_length()) - n))[:n]


def unary(g, positions, truth, width):
    h = len(positions)
    all_bits = tuple(range(h))
    assert all(not truth[x] or truth[x | (1 << i)] for i in all_bits for x in range(1 << h))

    @cache
    def counts(live):
        return g.thresholds([g.inputs[positions[i]] for i in live])

    def cut(t):
        @cache
        def clipped(live):
            lo = t - width
            hi = t - 1 - (h - len(live))
            weight = counts(live)
            if lo > hi:
                return weight(lo)
            pos = [g.inputs[positions[i]] if i in live else 0 for i in all_bits]
            neg = [clipped(tuple(k for k in live if k != i)) if i in live else 1
                   for i in all_bits]
            # An intentionally redundant two-sign circuit with a minterm per true word.
            terms = [g.meet(*(pos[i] if x & (1 << i) else neg[i] for i in all_bits))
                     for x, answer in enumerate(truth) if answer]
            return g.meet(weight(lo), g.join(weight(hi + 1), g.join(*terms)))

        result = clipped(all_bits)
        assert clipped.cache_info().currsize <= sum(comb(h, j) for j in range(width + 1))
        return result

    return [cut(t) for t in range(1, h + width + 1)]


def check(n, pieces, classes, width):
    g = Bank(n)
    scores = [unary(g, s, t, width) for s, t in pieces]
    weight = sorted_bits(g, g.inputs)
    layers = []
    for group in classes:
        active = [p for i in group for p in pieces[i][0]]
        assert len(active) == len(set(active))
        wires = [wire for i in group for wire in scores[i]]
        wires.extend(g.inputs[i] for i in range(n) if i not in active)
        layers.append([1] + sorted_bits(g, wires))
    ranks = range(n // width + 1)
    cuts = {r: weight[r * width - 1] for r in ranks if r}
    decisions = [g.meet(*(layer[(r + len(group)) * width]
                          for layer, group in zip(layers, classes))) for r in ranks]
    joint = len(g.ops)
    assert all(name in ("&", "|") for name, _, _ in g.ops)
    selected = select(g, cuts, decisions)
    values = g.evaluate()
    wrong_elsewhere, local_checks = 0, 0
    for x in range(1 << n):
        def bit(wire):
            return (values[wire] >> x) & 1
        ok = True
        for (s, t), score in zip(pieces, scores):
            u = sum(((x >> p) & 1) << i for i, p in enumerate(s))
            local = u.bit_count() + width * t[u]
            assert all(bit(wire) == (local >= j) for j, wire in enumerate(score, 1))
            local_checks += len(score)
            ok &= t[u]
        rank = x.bit_count() // width
        assert sum(map(bit, cuts.values())) == rank
        assert bit(decisions[rank]) == bit(selected) == ok
        wrong_elsewhere += sum(bit(w) != ok for w in decisions)
    return 1 << n, local_checks, wrong_elsewhere, joint, len(g.ops) - joint


def exercise():
    zeros = [False] * 16
    ones = [True] * 16
    threshold = [i.bit_count() >= 2 for i in range(16)]
    pairs = [(i & 3) == 3 or (i & 12) == 12 for i in range(16)]
    disjoint = [([0, 1, 2, 3], pairs), ([4, 5, 6, 7], threshold), ([8], [False, True])]
    same_core = [([0, 1, 2, i], (threshold if i % 2 else pairs)) for i in range(3, 10)]
    mixed = disjoint + same_core
    cases = [(disjoint, [[0, 1, 2]]), (same_core, [[i] for i in range(7)]),
             (mixed, [[0, 1, 2]] + [[i] for i in range(3, 10)]),
             ([([1, 2, 3, 4], zeros), ([5, 6, 7, 8], ones)], [[0, 1]])]
    print("width, primitives, words, local cuts checked, wrong off-rank, joint gates, added gates")
    wrong = checks = words = 0
    for width in (1, 2, 3, 5, 11):
        for pieces, groups in cases:
            result = check(10, pieces, groups, width)
            print(width, len(pieces), *result)
            words += result[0]
            checks += result[1]
            wrong += result[2]
    assert wrong > 0
    print("totals", words, checks, wrong)


if __name__ == "__main__":
    exercise()
