"""Four-label pointwise checks of the clipping proof, with exact integers."""

from collections import Counter
from itertools import combinations, product
from random import Random


BITS = tuple(range(4))
SIGNS = (-1, 1)
WORDS = tuple(product(SIGNS, repeat=4))
EDGES = tuple(combinations(BITS, 2))
SETS = ((0,), (1, 2), BITS)


def score(h, j, word):
    return sum(h[i] * word[i] for i in BITS) + sum(
        j[i, k] * word[i] * word[k] for i, k in EDGES
    )


def check(h, j, labels, scale, face, counts):
    edges = [e for e in EDGES if set(labels).intersection(e)]
    gaps = []

    def low(x, y):
        gaps.append(x - y)
        return min(x, y)

    def high(x, y):
        return -low(-x, -y)

    def mag(x):
        return high(x, -x)

    weights = {e: mag(j[e]) for e in edges}
    total = sum(weights.values())
    rho = [sum(weights[e] for e in edges if i in e) for i in BITS]
    signed = [sum(j[e] for e in edges if i in e) for i in BITS]
    costs = []
    for t in SIGNS:
        err = [mag(h[i] + t * signed[i]) for i in BITS]
        for k in labels:
            costs.append((high(high(rho[k] - t * h[k], total - rho[k]),
                               sum(err) - err[k]), k, t))
    delta, center, orient = min(costs)
    best = costs[0][0]
    for value, _, _ in costs[1:]:
        best = low(best, value)
    assert best == delta
    probe = low(mag(j[0, 1]), mag(j[2, 3]))
    d = 2 * delta + scale * probe
    gap_id = 0

    def excess(v):
        nonlocal gap_id
        gap_id += 1
        return high(0, v - scale**(2 * gap_id) * d)

    residual = j.copy()
    sums = [0] * 4
    shift = 0
    for e in edges:
        for t in SIGNS:
            value = excess(t * j[e])
            if value:
                assert center in e
                counts["positive edge slots"] += 1
            shift += value
            residual[e] -= t * value
            for i in e:
                sums[i] += value
    assert all(v <= abs(a) for v, a in zip(sums, h))
    hh = [a + v - 2 * low(v, high(scale * a, 0)) for a, v in zip(h, sums)]
    final = hh.copy()
    offset = shift
    forced = {}
    for i in labels:
        for t in SIGNS:
            value = excess(t * hh[i] - (rho[i] - sums[i]))
            if value:
                counts["positive field slots"] += 1
                forced[i] = t
            offset += value
            final[i] -= t * value

    assert len(gaps) == 3 * len(edges) + 16 + 8 * len(labels) + 2
    if face:
        counts["cone checks"] += 1
        assert all(x == 0 for x in residual.values()) and final == [0] * 4
        assert sum(g != 0 for g in gaps) <= 27 + 8 * len(labels)

    for word in WORDS:
        before = score(h, j, word)
        middle = score(hh, residual, word) + shift
        after = score(final, residual, word) + offset
        assert before <= middle <= after
        # Repair all clipped fields first, and only then the interactions.
        w = list(word)
        for i, t in forced.items():
            w[i] = t
        assert after <= score(hh, residual, w) + shift
        if score(hh, residual, w) + shift > score(h, j, w):
            w[center] = orient
            counts["center repairs"] += 1
        assert after <= score(h, j, w)
        counts["words"] += 1


def main():
    counts = Counter()
    rng = Random(10973)
    for labels in SETS:
        for center, t, fields, slack in product(labels, SIGNS, product(
                (-5, 0, 7), repeat=3), (0, 3)):
            j = dict.fromkeys(EDGES, 0)
            h = [0] * 4
            for i, v in zip((i for i in BITS if i != center), fields):
                j[tuple(sorted((i, center)))] = v
                h[i] = -t * v
            h[center] = t * (sum(map(abs, fields)) + slack)
            check(h, j, labels, 2, True, counts)
            # Also include near-cone prices with multiple clipped edges.
            for scale in (1, 2):
                a = [(x << 54) + rng.randrange(-3, 4) for x in h]
                b = {e: (v << 54) + rng.randrange(-3, 4) for e, v in j.items()}
                check(a, b, labels, scale, False, counts)
        for _ in range(256):
            h = [rng.randrange(-40, 41) for _ in BITS]
            j = {e: rng.randrange(-5, 6) for e in EDGES}
            check(h, j, labels, 1, False, counts)
    assert all(counts[key] > 0 for key in ("center repairs", "positive field slots"))
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
