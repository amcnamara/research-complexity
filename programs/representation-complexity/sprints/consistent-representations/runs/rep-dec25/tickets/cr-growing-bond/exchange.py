"""Exact finite checks for exchange.md. Run with Python 3.10 or later."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

vertices = tuple(range(4))
pairs = tuple(combinations(vertices, 2))
words = tuple(product((-1, 1), repeat=4))
halves = tuple(combinations(vertices, 2))


def score(word):
    return sum(word[i]*word[j] for i, j in pairs)


def splice(x, y, cut):
    return tuple(x[i] if i in cut else y[i] for i in vertices)


def correlated():
    # Three neighbors per vertex in this control. Integrate out all
    # unused edge signs, leaving the actual joint law of four spins.
    choices = [[e for e in pairs if i in e] for i in vertices]
    law = Counter()
    for selection in product(*choices):
        used = sorted(set(selection))
        for signs in product((-1, 1), repeat=len(used)):
            hidden = dict(zip(used, signs))
            w = tuple(hidden[e] for e in selection)
            law[w] += Q(1, 3**4 * 2**len(used))
    assert sum(law.values()) == 1 and len(law) == len(words)
    for cut in halves:
        gap = 0
        for x, y in product(words, repeat=2):
            change = score(x) + score(y) - score(splice(x, y, cut)) - score(splice(y, x, cut))
            gap += law[x]*law[y]*change
        assert gap == Q(2*4, 3**2)
    return len(halves) * len(words)**2


def wsign(e, state):
    return (-1)**((e & state).bit_count())


def hidden():
    # Scale by 2^20 per table and postpone division by label counts.
    # The edge index in each Walsh sign starts at one.
    scale = 2**20
    q = 4
    states = range(8)
    children = ((0, 1), (2, 3))

    def leaf(i, symbol, out):
        return scale + sum((scale >> q)*wsign(e, out)*symbol
                           for e, edge in enumerate(pairs, 1) if i in edge)

    def join(group, out, x, y):
        ans = scale
        for e, edge in enumerate(pairs, 1):
            if set(group).intersection(edge):
                ans += (scale >> q)*wsign(e, out)*prod(
                    wsign(e, state) for i, state in zip(group, (x, y)) if i in edge)
        return ans

    def root(x, y):
        ans = scale
        for e, edge in enumerate(pairs, 1):
            live = [state for group, state in zip(children, (x, y))
                    if set(group).intersection(edge)]
            # Two active leaves, one or two active joins below this root.
            ans += 2**(q*(2+len(live))) * prod(wsign(e, state) for state in live)
        return ans

    table = [leaf(i, bit, j) for i in vertices for bit in (-1, 1) for j in states]
    joins = {(g, o, x, y): join(g, o, x, y)
             for g in children for o, x, y in product(states, repeat=3)}
    last = {(x, y): root(x, y) for x, y in product(states, repeat=2)}
    table.extend(joins.values())
    table.extend(last.values())
    assert min(table) >= scale*(1-Q(6, 16)) and max(table) <= scale*(1+Q(6, 16))
    for w in words:
        messages = []
        for g in children:
            i, j = g
            messages.append([sum(joins[g, o, x, y]*leaf(i, w[i], x)*leaf(j, w[j], y)
                                 for x, y in last) for o in states])
        num = sum(val*messages[0][x]*messages[1][y] for (x, y), val in last.items())
        assert Q(num, scale**7 * 8**6) == 1+Q(score(w), scale)
        # The zero and unit source instead broadcasts a single selector.
        count = scale - len(pairs) + sum(
            2*(w[i] == w[j] == s) for i, j in pairs for s in (-1, 1))
        assert count == scale + score(w)
    return len(table), len(words)


def tree_masks(tree):
    if isinstance(tree, int):
        return [1 << tree]
    a, b = map(tree_masks, tree)
    return a + b + [a[-1] | b[-1]]


def forest():
    # Two blocks on eight leaves. Enumerate all placements on three trees.
    trees = [(((0, 1), (2, 3)), ((4, 5), (6, 7))),
             (0, (1, (2, (3, (4, (5, (6, 7))))))),
             ((0, (1, (2, 3))), (4, ((5, 6), 7)))]
    cases = 0
    for tree in trees:
        edges = tree_masks(tree)[:-1]
        for first in combinations(range(8), 4):
            blocks = (first, tuple(i for i in range(8) if i not in first))
            cuts = set()
            matching = []
            for block in blocks:
                cut = next(e for e in edges if sum((e >> i) & 1 for i in block) == 2)
                cuts.add(cut)
                matching.extend(zip([i for i in block if cut & (1 << i)],
                                    [i for i in block if not cut & (1 << i)]))
            # Each leaf belongs to the smallest selected subtree containing it.
            component = [min([255]+[e for e in cuts if e & (1 << i)]) for i in range(8)]
            assert all(component[i] != component[j] for i, j in matching)
            values = []
            for bits in product((0, 1), repeat=len(cuts)+1):
                colors = dict(zip(sorted(cuts | {255}), bits))
                values.append(sum(colors[component[i]] != colors[component[j]]
                                  for i, j in matching))
            assert sum(values)*2 == len(matching)*len(values)
            cases += 1
    return cases


def block_correction():
    # Smaller scale for the power check, with the same univariate identity.
    denominator = 64
    blocks = 3
    reserve = 64*blocks**4
    coeff = Counter({(1 << i) | (1 << j): Q(1, denominator) for i, j in pairs})
    power = Counter({0: Q(1)})
    for _ in range(32):
        out = Counter()
        for i, a in power.items():
            for j, b in coeff.items():
                out[i ^ j] += a*b
        power = out
    for j, b in power.items():
        coeff[j] -= (reserve-1)*b
    surplus = 1-sum(map(abs, coeff.values()))
    assert surplus > 0
    for w in words:
        z = Q(score(w), denominator)
        total = surplus
        for j, b in coeff.items():
            char = prod(w[i] for i in vertices if j & (1 << i))
            total += abs(b)*(1 + (1 if b >= 0 else -1)*char)**2/2
        assert total == 1+z-(reserve-1)*z**32
    samples = tuple(product([(-1,)*4, (1,)*4], repeat=blocks))
    tested = 0
    for cut in halves:
        def value(x, y):
            return prod(1+Q(score(splice(a, b, cut)), denominator) for a, b in zip(x, y))

        for x in samples:
            off = 0
            for y in samples:
                if x == y:
                    continue
                ratio = value(x, y)*value(y, x)/(value(x, x)*value(y, y))
                assert ratio < 1
                off += ratio**denominator
                tested += 1
            assert off < 1
    return len(words), tested


def probes():
    choices = (0, 1, 4, 16)
    rows = tuple(product(choices, repeat=3))
    tested = 0
    for x, y in combinations(rows, 2):
        i = next(i for i in range(len(x)) if x[i] != y[i])
        a, b = sorted((1+3*x[i], 1+3*y[i]))
        assert b*4 >= 13*a
        tested += 1
    return tested


if __name__ == "__main__":
    print("weighted exchanges", correlated())
    print("table entries and words", hidden())
    print("tree placements", forest())
    print("corrections and crossed powers", block_correction())
    print("probe pairs", probes())
