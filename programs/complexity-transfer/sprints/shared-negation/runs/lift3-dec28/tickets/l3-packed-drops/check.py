"""Structural finite checks for packing.md, synchronize.md and rings.md."""

from functools import cache
from itertools import combinations, combinations_with_replacement, product


def parts(xs, empty=False):
    xs = tuple(xs)
    return (s for n in range(not empty, len(xs) + 1) for s in combinations(xs, n))


@cache
def maximum(windows):
    """Independent subset enumeration of both optima. A point is one bit."""
    windows = sorted(windows, key=lambda p: p[1])
    greedy = []
    masks = []
    for a, b in windows:
        assert a < b
        masks.append((1 << b) - (1 << a))
        if not greedy or a >= greedy[-1]:
            greedy.append(b)
    best = 0
    for candidate in parts(masks):
        used = 0
        for mask in candidate:
            if mask & used:
                break
            used |= mask
        else:
            best = max(best, len(candidate))
    hits = min(z.bit_count() for z in range(1 << max((b for a, b in windows), default=0))
               if all(m & z for m in masks))
    assert best == len(greedy) == hits
    return best


def oracle_tests():
    """Use arbitrary inclusion-hard families, independent of a graph model."""
    cases = tasks = gaps = discarded = 0
    labels = range(5)
    # Three positive and two negative points, with equal labels permitted.
    for x0 in combinations_with_replacement(labels, 2):
        x = x0 + (4,)
        for y in combinations_with_replacement(labels, 2):
            pts = tuple(1 << i for i in range(len(x + y)))
            px, ny = pts[:3], pts[3:]
            values = dict(zip(pts, x + y))
            # A nested order on positive tops, including negative ties below.
            low = {t: (px[:i+1], tuple(b for b in ny if values[b] <= x[i]))
                   for i, t in enumerate(px)}
            possible = [sum(A + B) for A in parts(px) for B in parts(ny)
                        if min(map(values.get, A)) < max(map(values.get, B))]
            for seed in (*combinations(possible, 1), *combinations(possible, 2)):
                if len(seed) == 2 and seed[0] & seed[1] in seed:
                    continue

                def hard(A, B):
                    return any(s & sum(A + B) == s for s in seed)

                cases += 1
                minima, winners, highest, full_min, full_win = (set() for _ in range(5))
                top_min, top_win = set(), set()
                for t in px:
                    P, N = low[t]
                    if not hard(P, N):
                        continue
                    l = max(i for i in labels
                            if hard(tuple(a for a in P if values[a] >= i), N))
                    top_min.add((l, values[t]))
                    b = max(map(values.get, N))
                    top_win.add((max(values[a] for a in P if values[a] < b), values[t]))
                    for A in parts(P):
                        if t not in A:
                            continue
                        for B in parts(N):
                            if not hard(A, B):
                                continue
                            tasks += 1
                            b = max(map(values.get, B))
                            eligible = {values[a] for a in A if values[a] < b}
                            assert eligible
                            minima.add((min(eligible), b))
                            highest.add((max(eligible), b))
                            full_min.add((min(eligible), values[t]))
                            full_win.add((max(eligible), values[t]))
                            winners.update((a, b) for a in eligible)

                cuts = {(i, j) for i in labels for j in labels
                        if hard(tuple(a for a in px if values[a] >= i),
                                tuple(b for b in ny if values[b] <= j))}
                h0 = min(j for i, j in cuts)
                preds = {(max(a for a in x if a < b), b) for b in y if b >= h0}
                assert preds <= highest
                assert maximum(frozenset(top_min)) == maximum(frozenset(full_min))
                assert maximum(frozenset(top_win)) == maximum(frozenset(full_win))
                m = maximum(frozenset(minima))
                w = maximum(frozenset(winners))
                assert m == maximum(frozenset(cuts))
                assert m <= w == maximum(frozenset(highest)) == len({a for a, b in preds})

                def falls(lo):
                    word = [s for a, s in sorted([(a, 1) for a in x] +
                                                [(b, 0) for b in y if b >= lo])]
                    return sum(a > b for a, b in zip(word, word[1:]))

                assert w == falls(h0)
                discarded += w < falls(0)
                gaps += m < w
    assert gaps and discarded
    print("hardness families, tasks, strict rule gaps, early filter gains:",
          cases, tasks, gaps, discarded)


def combine(node, left, right, d):
    a, x = left
    b, y = right
    if node:
        return max(a, b), ((a >= d and x) or (b >= d and y))
    return min(a, b), ((a > d or x) and (b > d or y))


def selector_tests():
    count = junk = 0
    for ranks in product(range(5), repeat=3):
        for op in product((0, 1), repeat=4):
            def network(d, outs):
                x, y, z = zip(ranks, outs)
                shared = combine(op[0], x, y, d)
                a = combine(op[1], shared, z, d)
                b = combine(op[2], x, shared, d)
                return combine(op[3], a, b, d)
            rank = network(0, (0, 0, 0))[0]
            if not 1 <= rank <= 3:
                continue
            for goal in (0, 1):
                for bits in product((0, 1), repeat=3):
                    replies = tuple(goal if a == rank else b for a, b in zip(ranks, bits))
                    assert network(rank, replies) == (rank, goal)
                    count += 1
                    junk += goal not in set(bits) and goal in replies and len(set(replies)) > 1
    assert junk
    paddings = 0
    for height in range(1, 36):
        r = (height - 1).bit_length()
        for h in range(r, 10):
            base = 1 << h
            for step in (1, 1 << (h-r)):
                words = [base + step*i for i in range(height)]
                assert words[-1] - words[0] == step*(height-1)
                for i in range(h+3):
                    bins = [v >> (h+2-i) for v in words]
                    occupancy = max(bins.count(z) for z in set(bins))
                    assert occupancy*(1 << i) <= (1 << i) + 4*base//step
                    paddings += 1
    print("shared selectors, adversarial replies, padding checks:", count, junk, paddings)


def ring_tests():
    configurations = consequential = 0
    # A signal relation is a set of ordered bit pairs. Composition is along the ring.
    same = {(0, 0), (1, 1)}
    swap = {(0, 1), (1, 0)}
    for n in range(3, 11):
        for swaps in range(1, 1 << n):
            if swaps.bit_count() % 2 != 1:
                continue
            enabled = swaps
            while True:
                relation = same
                for i in range(n):
                    edge = swap if swaps >> i & 1 else same
                    if enabled >> i & 1:
                        edge = edge | {(0, 0)}
                    relation = {(a, c) for a, b in relation for t, c in edge if b == t}
                assert bool(relation & same) == bool(enabled)
                configurations += 1
                consequential += enabled.bit_count() == 1
                if enabled == 0:
                    break
                enabled = (enabled-1) & swaps
    # Under the incidence projection of links.py, a repair adds four fields.
    cases = singletons = 0
    for u, m, batches in product(range(2, 19), range(1, 10), range(1, 12)):
        w = 4*u
        for offset in range(w):
            calibration = next(i for i in range(u) if (offset + 4*i) % w >= 4)
            start = offset + 4*calibration + w*m*batches
            first = start//w
            consumed = set()
            for b in range(batches):
                for i in range(m):
                    weight = start - w*(m*b+i)
                    top = weight//w
                    assert (weight-4)//w == top
                    saved = (weight-w)//w
                    assert saved + 1 == top and top not in consumed
                    consumed.add(top)
            assert consumed == set(range(first - m*batches + 1, first + 1))
            singletons += len(consumed)
            cases += 1
    print("ring settings, sole repairs, pooled paths families, singleton drops:",
          configurations, consequential, cases, singletons)


if __name__ == "__main__":
    oracle_tests()
    selector_tests()
    ring_tests()
