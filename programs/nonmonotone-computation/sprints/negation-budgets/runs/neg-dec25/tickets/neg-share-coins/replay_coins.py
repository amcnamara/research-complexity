"""Replay the scalar mixture, recovery gates and sharp record examples.

Use PYTHONPATH=experiments plus the sibling neg-share directory, as in checks.md.
The only probabilistic steps here are enumerated exactly.
"""
from itertools import product

from check_residue_and_shared_inverters_on_clique_permissions import layer_flags
from check_shared_negations_on_matching_products import pack
from graphic_nullity_gates_for_bipartite_matching_witnesses import GateList, sorted_counts
from replay import sweep


def combine(c, flags, wires):
    return c.fold(14, (c.both(f, w) for f, w in zip(flags, wires, strict=True)), 0)


def at_least(cuts, index):
    return cuts[min(index, len(cuts)-1)]


def selector(start, default):
    """Three of eight descending pairs kept. The address is little-endian."""
    c = GateList(34)
    above, _ = sorted_counts(c, list(range(34)) + [33])
    labels = []
    for z in range(36):
        target = int(z % 4 == 3)
        pair = (z-3)//4
        kept = not 0 <= pair < 8 or (pair-start) % 8 < 3
        labels.append(target if kept else default)
    score = []
    drops = 0
    for z, bit in enumerate(labels):
        drops += int(z > 0 and labels[z-1] > bit)
        score.append(2*drops + bit)
    assert drops == 3 and score == sorted(score)
    cuts = [above[score.index(j)] for j in range(8)]
    flags = layer_flags(c, cuts[::2], range(4))
    ans = combine(c, flags, cuts[1::2])
    assert len(c.inversions) == 2
    return c, ans


def scalar_replay(programs):
    examples = [(1 << w)-1 | (a << 32) for w in range(33) for a in range(4)]
    inputs = pack(examples, 34)
    mask = (1 << len(examples))-1
    votes = [c.evaluate(inputs, mask)[out] for c, out in programs]
    successes = []
    for i, x in enumerate(examples):
        target = ((x & ((1 << 32)-1)).bit_count() + (x >> 32)) % 4 == 3
        successes.append(sum((y >> i & 1) == target for y in votes))
    assert min(successes) == 11
    print('scalar outcomes, weight-address tests, minimum successes, max gates',
          len(programs), len(examples), min(successes), max(len(c.ops)-2 for c, _ in programs))


def recovery_base(programs):
    # Repeat the support list 63 times for the proof parameters h=16, B=3.
    # Sort one copy, scaling every cut index instead of duplicating equal wires.
    c = GateList(32)
    repeats, cell, low = 63, 19*16, 22*16
    assert repeats*len(programs) == 63*16

    def test(cuts, bound):
        return at_least(cuts, (bound+repeats-1)//repeats)

    even, sums = [], []
    for i in range(4):
        pairs = [sweep(c, src, out, i, u) for src, out in programs for u in range(4)]
        a, _ = sorted_counts(c, [p for p, _ in pairs if p != c.one])
        # The omitted p's must be exactly the sixteen [u >= 0] wires.
        assert len(a) == 3*len(programs)+2
        z, _ = sorted_counts(c, [p for _, p in pairs])
        even.append([test(a, j*cell) for j in range(10)])
        sums.append([test(z, (j+1)*cell+low) for j in range(10)])

    all_cuts, _ = sorted_counts(c, [w for row in even for w in row[1:]])
    decoders = []
    for i in range(4):
        other, _ = sorted_counts(c, [w for r, row in enumerate(even) if r != i for w in row[1:]])
        group = []
        for g in range(37):
            group.append(c.fold(14, (c.both(c.both(even[i][j], sums[i][j]),
                                           at_least(other, max(0, g-j)))
                                     for j in range(10)), 0))
        decoders.append(group)
    assert not c.inversions
    return c, all_cuts, decoders


def recovery_replay(programs):
    c, cuts, decoders = recovery_base(programs)
    inputs = pack([(1 << w)-1 for w in range(33)], 32)
    universe = (1 << 33)-1
    correct = [0]*33
    costs = []
    for start in range(37):
        kept = sorted((start+i) % 37 for i in range(25))
        before = len(c.ops)
        flags = layer_flags(c, cuts, kept)
        out = [combine(c, flags, [row[g] for g in kept]) for row in decoders]
        assert len(c.inversions) == 5
        costs.append(len(c.ops)-2)
        v = c.evaluate(inputs, universe)
        for w in range(33):
            g = sum(v[p] >> w & 1 for p in cuts[1:-1])
            y = [v[p] >> w & 1 for p in out]
            ok = y == [int((w+i) % 4 == 3) for i in range(4)]
            assert ok or g not in kept
            correct[w] += ok
        # The next rotation is a separate outcome on the same positive base.
        for column in (c.ops, c.left, c.right):
            del column[before:]
        c.inversions.clear()
    assert min(correct) >= 25
    print('joint rotations, minimum successes, NOTs, max gates', 37, min(correct), 5, max(costs))


def four_address_bound():
    # Maximum matches of a monotone segment are attained by a constant
    # one-hot answer. Enumerate all final segment starts by dynamic programming.
    hits = [0]*34
    for runs in range(1, 34):
        hits = [0]+[max(hits[a] + (end-a+3)//4 for a in range(end))
                    for end in range(1, 34)]
        if runs == 16:
            assert hits[33] == 20
        if hits[33] >= 22:
            assert runs == 19
            print('max hits in 16 intervals, first interval count with 22 hits', 20, runs)
            break


def nineteen_records():
    inputs = pack([(1 << w)-1 for w in range(33)], 32)
    correct = [0]*33
    costs = []
    for color, extra in enumerate(((28, 29), (0, 30), (31, 32))):
        skip = set(extra) | {w for w in range(1, 28) if ((w-1)//3) % 3 == color}
        hits = [w for w in range(33) if w not in skip]
        assert len(hits) == 22
        # Extend left at the first retained weight and right through each gap.
        starts = [0] + [b for a, b in zip(hits, hits[1:]) if (b-a) % 4]
        assert len(starts) == 19
        labels = [3-hits[0]%4] + [3-b%4 for b in starts[1:]]
        c = GateList(32)
        cuts, _ = sorted_counts(c, list(range(32)))
        flags = layer_flags(c, cuts, starts)
        out = [c.fold(14, (f for f, b in zip(flags, labels, strict=True) if b == a), 0)
               for a in range(4)]
        assert len(c.inversions) == 5
        costs.append(len(c.ops)-2)
        v = c.evaluate(inputs, (1 << 33)-1)
        for w in range(33):
            ok = [v[p] >> w & 1 for p in out] == [int((w+i) % 4 == 3) for i in range(4)]
            assert ok or w in skip
            correct[w] += ok
    assert min(correct) == 2
    print('19 records, outcomes, minimum successes, max gates', 3, min(correct), max(costs))


def path(vertices, r):
    m = len(vertices)
    return [vertices[(r + (i//2 if i % 2 == 0 else -(i+1)//2)) % m] for i in range(m)]


def windows(B, levels):
    t = sum(map(len, levels))
    assert all(len(v) >= 6*B+2 for v in levels[1:-1])
    assert len(levels[0]) == len(levels[-1]) == 1
    word = [v for r in range(3*B+1) for group in levels for v in path(group, r)]
    count = [0]*t
    found = set()
    for s in range(3*B*t+1):
        support = frozenset(word[s:s+3])
        assert len(support) == 3 and support not in found
        found.add(support)
        score = [2*n + (i in support) for i, n in enumerate(count)]
        assert max(score) <= 6*B+1
        for high, low in zip(levels, levels[1:]):
            assert min(score[i] for i in high) >= max(score[i] for i in low)
        if s:
            assert all(u <= v for u, v in zip(previous, score, strict=True))
        previous = score
        if s < 3*B*t:
            count[word[s]] += 1
    assert count == [3*B]*t
    print('B, outputs, incomparable words, necessary joint records',
          B, t, len(found), (2*len(found)+2)//3)


if __name__ == '__main__':
    library = [selector(i, b) for i, b in product(range(8), range(2))]
    scalar_replay(library)
    recovery_replay(library)
    four_address_bound()
    nineteen_records()
    for B in (1, 3, 7):
        for t in (6*B+4, 6*B+5):
            windows(B, [[0], list(range(1, t-1)), [t-1]])
    windows(1, [[a for a in range(256) if a.bit_count() == w] for w in range(8, -1, -1)])
