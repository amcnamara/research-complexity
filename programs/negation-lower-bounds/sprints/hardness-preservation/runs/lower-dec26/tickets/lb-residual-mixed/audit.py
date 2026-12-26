"""Finite adverse checks for triangle.md and address.md. Run without -O."""
from itertools import combinations, product

M, K, C = 11, 6, 3
S = (K + 1) // 2
WORDS = range(1 << M)


def image(values):
    return sum(1 << x for x in {v % M for v in values})


def contains(word, part):
    return (word & part) == part


def seed_table():
    supports = set()
    for coeff in product(range(M), repeat=C):
        word = image(sum(a * t**i for i, a in enumerate(coeff))
                     for t in range(1, K + 1))
        if word.bit_count() >= S:
            supports.add(word)
    h = [any(contains(x, w) for w in supports) for x in WORDS]
    losers = [x for x in WORDS if not h[x]]
    maximal = [x for x in losers if all(h[x | (1 << j)] for j in range(M)
                                       if not x & (1 << j))]
    assert (len(supports), len(losers), len(maximal)) == (539, 122, 55)
    print("supports, losers, maximal", len(supports), len(losers), len(maximal))
    return h, losers, maximal


def triangle(h, losers, support):
    a = support & -support
    b = support ^ a
    assert a in losers and b in losers
    # A tag reads just the two slices. Exhaust the actual projected words.
    for left, right in product({w & a for w in WORDS}, {w & b for w in WORDS}):
        y = left | right
        assert h[y] == (y.bit_count() >= S) == (left == a and right == b)
    states = {(contains(y, a), contains(y, b), h[y]) for y in WORDS}
    counts = [0] * 4
    for row in product(states, repeat=3):
        wins = sum(v for _, _, v in row)
        active = sum(row[i][0] and row[(i + 1) % 3][1] for i in range(3))
        counts[wins] = max(counts[wins], active)
    assert counts == [1, 2, 2, 3]
    # One row per target with the two associated selectors.
    triples = [{i, 3 + i, 3 + (i + 1) % 3} for i in range(3)]
    assert min(len(pins) for size in range(7) for pins in combinations(range(6), size)
               if all(t.intersection(pins) for t in triples)) == 2
    for pos, value in product(range(6), losers):
        i = next(j for j, t in enumerate(triples) if pos not in t)
        w = [0] * 6
        w[pos] = value
        w[i], w[3 + i], w[3 + (i + 1) % 3] = support, a, b
        assert sum(map(h.__getitem__, w)) == 1
        masked = 0
        for j in range(3):
            tag = (w[3 + j] & a) | (w[3 + (j + 1) % 3] & b)
            if h[tag]:
                masked |= w[j]
        assert h[masked]
    print("triangle maxima, one-pin tests", counts, 6 * len(losers))


def addresses(h, losers, maximal, support):
    # Small control with two active addresses allowed and two separating maps.
    g, d = 6, 3
    tags = maximal[:g]
    maps = [[i // 3 for i in range(g)], [i % 3 for i in range(g)]]
    assert all(any(f[i] != f[j] for f in maps)
               for i, j in combinations(range(g), 2))
    assert all([tag for tag in tags if contains(y, tag)] ==
               ([y] if y in tags else []) for y in losers)

    def test(words, selected):
        answers = []
        for f in maps:
            buckets = [0] * (max(f) + 1)
            for i in selected:
                buckets[f[i]] |= words[i]
            answers.append(any(h[x] for x in buckets))
        return answers

    # Untagged losers collapse to zero. One selected target always loses.
    # With two addresses active, all six words are tagged, so this is exact.
    false_passes = [0, 0]
    total = 0
    for row in product([0, *tags], repeat=g):
        selected = [i for i, tag in enumerate(tags) if row.count(tag) >= d]
        assert len(selected) <= 2
        if len(selected) == 2:
            assert 0 not in row
        answers = test(row, selected)
        assert not all(answers)
        for j, v in enumerate(answers):
            false_passes[j] += v
        total += 1
    assert all(false_passes)
    print("address patterns, single-map false passes", total, false_passes)

    # Arbitrary losing pins preserve witnesses exhibited with pinned zeros.
    checked = 0
    for size in range(g - d):
        for pins in combinations(range(g), size):
            i, *rest = sorted(set(range(g)) - set(pins))
            w = [0] * g
            w[i] = support
            for j in rest[:d]:
                w[j] = tags[i]
            selected = [j for j, tag in enumerate(tags)
                        if sum(contains(y, tag) for y in w) >= d]
            assert i in selected and sum(map(h.__getitem__, w)) == 1
            assert all(test(w, selected))
            checked += 1
    print("address pin sets below bound", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    h, losers, maximal = seed_table()
    support = image((2 * i - K - 1)**2 for i in range(1, K + 1))
    assert support.bit_count() == S and h[support]
    triangle(h, losers, support)
    addresses(h, losers, maximal, support)
