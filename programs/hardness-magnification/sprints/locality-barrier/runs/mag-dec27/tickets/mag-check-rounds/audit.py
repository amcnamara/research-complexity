"""Finite checks of the probability estimates and the replay interface.

All data below are synthetic. No input files or nonstandard modules.
"""
from collections import Counter
from itertools import combinations, product
from math import perm


def walks():
    """Exact integers for four layers on the 4 by 4 grid."""
    k = 1
    while 1200 * 19**k > 20**k:  # R = 4, use 19/20 above the lazy norm
        k += 1
    vertices = range(16)
    adj = []
    for i in vertices:
        x, y = divmod(i, 4)
        moves = [i] * 8
        for sign, bias in product((-1, 1), (0, 1)):
            moves.append(4*((x + sign*(2*y+bias)) % 4) + y)
            moves.append(4*x + (y + sign*(2*x+bias)) % 4)
        adj.append(moves)
    assert all(m.count(j) == adj[j].count(i)
               for i, m in enumerate(adj) for j in vertices)
    # Rows of 16^k times the powered lazy transition.
    P = [[int(i == j) for j in vertices] for i in vertices]
    for _ in range(k):
        P = [[sum(P[i][v] for v in adj[j]) for j in vertices] for i in vertices]
    assert all(sum(row) == 16**k for row in P)
    allowed = [(0, 2, 4), (1, 3, 9), (1, 8, 10), (4, 7, 12)]

    def mass(skipped):
        # A weight of one denotes a skipped site. Two denotes a read.
        v = {i: 1 for i in allowed[0]}
        for j, layer in enumerate(allowed):
            if j:
                v = {i: sum(w*P[a][i] for a, w in v.items()) for i in layer}
            for i in layer:
                v[i] *= 1 if (j, i) in skipped else 2
        return sum(v.values())

    sites = [(j, i) for j, layer in enumerate(allowed) for i in layer]
    den = mass(set())
    nums = [mass(set(F)) for F in combinations(sites, 6)]
    assert den > 0 and 5**4 * max(nums) < 4**4 * den
    print("walk steps, skipped sets, maximum conditional mean",
          k, len(nums), round(max(nums) / den, 6))


def histories():
    # Each active block has two pairs and two random data sites. Block 1
    # is early. Blocks 0 and 2 act later, at the same time. All remaining
    # readings are zero. The hypothetical string z has four possibilities.
    supports = list(combinations(range(4), 2))

    def choose(z):
        return (z & 1, 2 + ((z >> 1) & 1))

    def read(x, pair):
        return sum(x.get(i, 0) << j for j, i in enumerate(pair))

    totals = []
    for z in range(4):
        leaves = 0
        for sites in product(supports, repeat=3):
            preimages = Counter()
            hidden = {}
            for data in product((0, 1), repeat=6):
                x = [dict(zip(sites[i], data[2*i:2*i+2])) for i in range(3)]
                first = read(x[1], choose(z))
                used = (choose(first ^ z), choose(z), choose(z + 3*first))
                trace = tuple(read(a, p) for a, p in zip(x, used))
                preimages[trace] += 1
                unseen = sum(len(a.keys() - set(p)) for a, p in zip(x, used))
                assert hidden.setdefault(trace, unseen) == unseen
            assert all(size == 2**hidden[r] for r, size in preimages.items())
            leaves += len(preimages)
        totals.append(leaves)
    fixed = sum(2**len(set(s) & set(choose(0))) for s in supports)
    leaked = sum(max(2**len(set(s) & set(choose(z))) for z in range(4))
                 for s in supports)
    assert fixed == 13 and leaked == 20 and totals == [fixed**3]*4
    print("leaf sums by advice, one-block fixed and leaked", totals, fixed, leaked)


def moments():
    # Every binary history tree through three steps with a Boolean event
    # on each edge. The budget in this computation is twice its true value.
    for bits in range(1 << 14):
        counts = []
        budget = 0
        for path in product((0, 1), repeat=3):
            node = hits = twice = 0
            for turn in path:
                labels = (bits >> (2*node)) & 3
                twice += labels.bit_count()
                hits += (labels >> turn) & 1
                node = 2*node + 1 + turn
            counts.append(hits)
            budget = max(budget, twice)
        for k in range(1, 4):
            assert sum(perm(x, k) for x in counts)*2**k <= 8*budget**k
    print("adaptive trees", 1 << 14)


def replay():
    """Small interface test. Sizes are chosen to exercise the logic only."""
    boundary = (0, 1, 2, 13, 14, 15)
    main = range(3, 13)
    batches = ((3, 4, 5), (6, 7, 8), (9, 10, 11), (12,))
    # Synthetic catalogue with correlations, changes on both sides of a
    # pair, and ambiguities confined to the first round.
    outer = ((), (0,), (2, 3, 26), (1, 5, 30, 31))
    inner = ((), (6, 8, 10), (12, 13, 14, 15), (13, 16), (15, 17))
    later = ((), (18, 19, 22), (19, 20, 21, 25), (18, 20, 22, 23, 24))
    catalogue = [frozenset(a+b+c) for a, b, c in product(outer, inner, later)]
    assert len(set(catalogue)) == 80
    counts = Counter()

    def pair(i):
        return (2*i, 2*i+1)

    def context(known, batch):
        # From scratch, replay only earlier batches from this phase.
        start = 3 if batch[0] == 3 else (12 if batch[0] == 12 else 6)
        base = {a: b for a, b in known.items() if a < 2*start}
        cell = [w for w in catalogue if all((a in w) == b for a, b in base.items())]
        y = cell[0]
        high = Counter()
        for i in range(start, batch[0]):
            for j in batch:
                for a in pair(j):
                    prob_num = sum((a in w) != (a in y) for w in cell)
                    high[a] += 5*prob_num >= len(cell)
            cell = [w for w in cell if all((a in w) == known[a] for a in pair(i))]
        marks = {a for a in high if high[a] >= 3}
        return y, marks

    def ref(values):
        return next(w for w in catalogue
                    if all((a in w) == values[a] for i in main for a in pair(i)))

    for x in catalogue:
        truth = {a: a in x for a in range(32)}
        y0 = ref(truth)
        before = counts["successful replays"]
        for mask in product((0, 1), repeat=6):
            chosen = dict(zip(boundary, mask))
            first = {i: pair(i)[chosen[i]] for i in boundary}
            if any(set(pair(i)) & (x ^ y0) and a not in (x ^ y0) for i, a in first.items()):
                counts["unsuitable masks"] += 1
                continue
            readings = {a: a in x for a in first.values()}
            lead = {a: b for a, b in readings.items() if a < 6}
            first_flags = [(a ^ 1) in (x ^ y0) for a in first.values() if a in (x ^ y0)]
            # A positive-probability witness policy for this fixed word
            # and mask. Give every unused mark pattern the opposite side.
            policy, double, rank = {}, set(), 0
            prior = lead.copy()
            for batch in batches:
                y, marks = context(prior, batch)
                for i in batch:
                    p = pair(i)
                    pattern = tuple(a in marks for a in p)
                    counts["marked pairs"] += any(pattern)
                    active = [a for a in p if a in (x ^ y)]
                    side = (active[0] & 1) if active else (i & 1)
                    for state in product((False, True), repeat=2):
                        policy[i, state] = side if state == pattern else 1-side
                    readings[p[side]] = p[side] in x
                    if len(active) == 2:
                        double.add(rank)
                    rank += bool(active)
                    prior.update((a, a in x) for a in p)
            # Reconstruct using only the chosen observations and advice.
            # Select a whole batch before consulting any of its data.
            known, rank = lead.copy(), 0
            for batch in batches:
                y, marks = context(known, batch)
                select = [pair(i)[policy[i, tuple(a in marks for a in pair(i))]]
                          for i in batch]
                for a in select:
                    changed = readings[a] != (a in y)
                    known[a] = readings[a]
                    known[a ^ 1] = ((a ^ 1) in y) ^ (changed and rank in double)
                    rank += changed
            assert len(readings) == 16 and ref(known) == y0
            reference = ref(known)
            k = 0
            for a in first.values():
                changed = readings[a] != (a in reference)
                known[a] = readings[a]
                known[a ^ 1] = ((a ^ 1) in reference) ^ (changed and first_flags[k])
                k += changed
            assert known == truth and k == len(first_flags)
            counts["successful replays"] += 1
            counts["double ranks"] += len(double)
            counts["first doubles"] += sum(first_flags)
        assert counts["successful replays"] > before
    assert all(v > 0 for v in counts.values()) and len(counts) == 5
    assert counts["successful replays"] + counts["unsuitable masks"] == 80*64
    # On the empty word and all-left first mask, the unused tail bit
    # at 27 can hide a word outside the catalogue. A distinct absence
    # record excludes this ambiguity even if its read policy is identical.
    outside = frozenset({27})
    empty_reads = [2*i for i in boundary] + [2*i+(i & 1) for i in main]
    assert catalogue[0] == frozenset() and outside not in catalogue
    assert all(a not in outside for a in empty_reads)
    print(dict(counts))


if __name__ == "__main__":
    walks()
    histories()
    moments()
    replay()
