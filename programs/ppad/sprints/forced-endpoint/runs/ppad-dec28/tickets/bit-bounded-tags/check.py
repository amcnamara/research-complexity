"""Finite regression checks for the proofs. Run with assertions enabled."""
from itertools import permutations, product
from math import comb

BITS = (0, 1)


def endpoints(n, gate):
    vertices = list(product(range(1 << n), BITS, BITS))
    zero = (0, 0, 0)
    succ, pred = {}, {}
    for v in vertices:
        z, t, j = v
        if gate(z, t):
            succ[v], pred[v] = (z, t, 1), (z, t, 0)
        else:
            succ[v] = pred[v] = (z, t, 1 - j)
    assert pred[zero] == zero != succ[zero] and pred[succ[zero]] == zero
    out = {}
    for v in vertices:
        sign = int(succ[pred[v]] == v) - int(pred[succ[v]] == v)
        if sign and v != zero:
            out[v] = sign
    return out


def tags(sign, own, other, earlier, cancel):
    """Disjoint slots. Every element is one accepted sign."""
    a = own and earlier
    b = own and other
    slots = [(-1, a), (1, a and b)] if sign == 1 else [
        (1, own), (1, own), (-1, b), (-1, a or b)]
    codes = [sign]
    for i, (orientation, val) in enumerate(slots):
        codes.extend([orientation] * int(val))
        codes.extend([1, -1] * (cancel + i))
    assert len(codes) <= 1 + len(slots) * (1 + 2 * (cancel + 3))
    return codes


def check_counts():
    rows = 0
    for sign, own, other, early, extra in product((-1, 1), BITS, BITS, BITS, (0, 1, 32)):
        codes = tags(sign, own, other, early, extra)
        assert codes[0] == sign
        assert sum(codes) == (1 - early if own and not other else sign)
        rows += 1
    for g, delta in product(range(81), (0, 2)):
        f = g + delta
        assert comb(f, 2) + comb(g + 1, 2) - f * g == delta // 2
        assert comb(f, 2) + comb(g + 1, 2) + f * g <= (f + g) ** 2
    # A small gap permits arbitrary cancellation in the absence of the count rule.
    huge = [1] + [1, -1] * (1 << 14)
    assert sum(huge) == 1 and len(huge) == 32769
    print(rows, "slot tests, 162 pair identities, cancellation control")


def single_limit(pairs, labels, word):
    if pairs[word] == 1:
        return [1]
    opposite = sorted(w for w in pairs if labels[w[0]] != labels[word[0]])
    codes = [-1, 1, 1]
    for i, _ in enumerate(opposite):
        # Inner earlier-pair indicator can have cancellation even when false.
        inner = [1, -1] + [1] * int(i > 0)
        codes.extend(([-1] + inner) * 2)
    return codes


def check_graphs():
    a, d, e = (0, 0, 1), (0, 1, 0), (0, 1, 1)
    trials = 0
    for n in range(4):
        size = 1 << n
        left = endpoints(n, lambda z, t: z == 0)
        assert left == {a: 1, d: -1, e: 1}
        for values in product(BITS, repeat=size):
            r = sum(values)
            right = endpoints(n, lambda z, t: values[z] if t else z == 0)
            assert right[a] == 1 and len(right) == 1 + 2 * r
            for b, mode in product(BITS, ("source", "sink", "sinks", "disjoint")):
                left_label = {x: b ^ {"source": j, "sink": t, "sinks": 1 - j,
                                      "disjoint": 0}[mode] for x in left for _, t, j in [x]}
                right_label = {y: b ^ (1 if mode == "disjoint" else y[1]) for y in right}
                pairs = {(x, y): left[x] * right[y] for x, y in product(left, right)
                         if left_label[x] == right_label[y]}
                trials += 1
                if mode == "disjoint":
                    assert not pairs
                    continue
                fixed = {(x, y): s for (x, y), s in pairs.items() if left_label[x] == b}
                expected = {"source": {(d, a): -1}, "sink": {(a, a): 1},
                            "sinks": {(a, a): 1, (e, a): 1}}[mode]
                assert fixed == expected
                assert len(pairs) == len(fixed) + (3 - len(fixed)) * 2 * r
                assert sum(pairs.values()) == sum(fixed.values())
                seen = set()
                weights = {}
                for w in sorted(pairs):
                    label = left_label[w[0]]
                    copies = tags(pairs[w], True, r > 0, label in seen, len(seen))
                    assert copies[0] == pairs[w]
                    weights[w] = sum(copies)
                    seen.add(label)
                assert seen == ({0, 1} if r else {b})
                assert (weights == pairs if r else sum(weights.values()) == 1)
                baseline = sum(weights[w] for w in fixed)
                if mode == "source":
                    for w in pairs:
                        copies = single_limit(pairs, left_label, w)
                        assert copies[0] == pairs[w]
                        assert sum(copies) == (pairs[w] if r else 1)
                        assert r or len(copies) == 3
                assert baseline == {"source": 1 - 2 * bool(r), "sink": 1,
                                    "sinks": 1 + bool(r)}[mode]
    print(trials, "complete graph-pair checks through three witness bits")


def world(sample, i):
    """Scaled order model. The second coded set depends on the first."""
    raw, first, second = sample
    marks = {0: (), 1: (raw[0],), 2: (raw[1],), 3: raw[:2]}[i]
    row = frozenset(marks)
    block = frozenset(first[:2 + int(bool(row))])
    follow = frozenset(second[:2 + int((0 in block) != (1 in block))])
    return row, block, follow


def record(view):
    row, first, second = view
    # A direct probe, an adaptive choice, then probes selected by acceptance.
    cells = [(1, 0), (2, int(0 in first)), (0, int(0 in second))]
    for z in range(4):
        if z in row or (z in first and (z + 1) % 4 in second):
            cells.extend([(0, z), (1, z), (2, (z + 1) % 4)])
    return cells


def interchange(sample, part, a, b):
    seq = list(sample[part])
    seq[a], seq[b] = seq[b], seq[a]
    return sample[:part] + (tuple(seq),) + sample[part + 1:]


def moves(view, i, part):
    if part == 0:
        return [x for x in range(4) if x != i - 1][:2]
    return [2, 3] if len(view[part]) == 2 else [0, 1]


def check_orders():
    samples = 0
    hits = [0, 0, 0]
    for sample in product(tuple(permutations(range(4))), repeat=3):
        samples += 1
        views = [world(sample, i) for i in range(4)]
        for part in (1, 2):
            for v in views:
                assert (v[part] ^ views[0][part]) <= {sample[part][2]}
        for i, view in enumerate(views[:3]):
            for pos, (part, cell) in enumerate(record(view)):
                # First two raw ranks are marks, third coded rank is the pivot.
                ranks = [j for j in range(2) if j + 1 != i] if part == 0 else [2]
                for j in ranks:
                    if sample[part][j] != cell:
                        continue
                    for move, partner in enumerate(moves(view, i, part)):
                        changed = interchange(sample, part, j, partner)
                        new_view = world(changed, i)
                        assert new_view == view
                        # Invert given just changed sample, i, pos and event type.
                        block, old_cell = record(new_view)[pos]
                        target = 2 if block else j
                        rank = changed[block].index(old_cell)
                        assert moves(new_view, i, block).index(rank) == move
                        assert interchange(changed, block, target, rank) == sample
                        hits[part] += 1
    assert samples == 24 ** 3 and all(hits)
    # Exact finite checks of the sufficient inequality for one example clock.
    for n in (1024, 2048, 4096):
        p = 1 << (n // 7)
        assert (p + 2) ** 2 * (p + 1) * n ** 3 < 1 << ((n + 1) // 2 - 1)
    print(samples, "shared order samples, moves checked by row", hits)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_counts()
    check_graphs()
    check_orders()
