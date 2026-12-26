"""Finite audit of (4) and (10) in ge-order-unbalanced, on positive demands.

Use row-major bits. Generate all integral tables with scaled margins, then
compare their support upsets with the column-set inequalities. Test every
positive/negative refinement of each edge set by Boolean inversion.
"""
from collections import Counter
from itertools import product
from math import comb


def scaled_supports(u):
    t, m = len(u), 1 + sum(u)
    goal = tuple(t * d + 1 for d in u)
    rows = [(r, sum((v > 0) << j for j, v in enumerate(r)))
            for r in product(range(t + 1), repeat=t) if sum(r) == t]
    hits = bytearray(1 << (m * t))

    def visit(i, left, support):
        if i == m:
            assert not any(left)
            hits[support] = 1
            return
        for row, bits in rows:
            rest = tuple(x - y for x, y in zip(left, row))
            if min(rest) >= 0:
                visit(i + 1, rest, support | (bits << (t * i)))

    visit(0, goal, 0)
    for j in range(m * t):
        bit = 1 << j
        for e in range(len(hits)):
            if e & bit:
                hits[e] |= hits[e ^ bit]
    return hits


def audit(u):
    t, m = len(u), 1 + sum(u)
    hits = scaled_supports(u)
    demands = [(s, 1 + sum(v for j, v in enumerate(u) if s >> j & 1))
               for s in range(1, 1 << t)]
    counts = Counter()
    peak, witness = 0, None
    for w, possible in enumerate(hits):
        assert possible == all(
            sum(bool((w >> (i * t)) & s) for i in range(m)) >= d
            for s, d in demands)
        if not possible:
            counts[0] += 1 << w.bit_count()
            continue
        # For fixed union w, index all possible negative sets q inside w.
        # Start with H(w minus q) and take differences along each coordinate.
        negative = [0]
        k = w
        while k:
            bit = k & -k
            negative += [x | bit for x in negative]
            k ^= bit
        values = [hits[w ^ q] for q in negative]
        step = 1
        while step < len(values):
            for block in range(step, len(values), 2 * step):
                for i in range(block, block + step):
                    values[i] -= values[i - step]
            step *= 2
        counts.update(map(abs, values))
        for j, v in enumerate(values):
            if abs(v) > peak:
                peak = abs(v)
                witness = (w ^ negative[j], negative[j], v)
    assert counts.total() == 3 ** (m * t)
    assert peak <= 16 ** m
    p, q, value = witness
    sub, direct = q, 0
    while True:
        direct += (-1) ** sub.bit_count() * hits[p | sub]
        if not sub:
            break
        sub = (sub - 1) & q
    assert direct == value
    print(u, "graphs", len(hits), "mixed pairs", counts.total(),
          "magnitudes", sorted(counts.items()), "peak (P, Q, value)", witness)


def compositions(h, b):
    if b == 1:
        yield (h,)
        return
    for d in range(h + 1):
        for rest in compositions(h - d, b - 1):
            yield (d,) + rest


def response_example(a, b):
    """Evaluate the row term in the closeout directly against (3) and (4)."""
    h, m = a - 2, a - 1
    subsets = [tuple(j for j in range(b) if mask >> j & 1)
               for mask in range(1, 1 << b)]
    profiles = list(compositions(h, b))
    demands = [[1 + sum(u[j] for j in subset) for subset in subsets]
               for u in profiles]
    tested = 0
    for s in range(h + 1):
        assert b + (s + 1) + m + (b - 2) == 2 * b + h + s
        responses = [0] * len(profiles)
        for chosen in range(1 << (s + 1)):
            # Neighbors of the first column are the selected optional edges.
            columns = [chosen, (1 << m) - 1] + [1] * (b - 2)
            counts = []
            for subset in subsets:
                rows = 0
                for j in subset:
                    rows |= columns[j]
                counts.append(rows.bit_count())
            for i, needs in enumerate(demands):
                if all(x >= y for x, y in zip(counts, needs)):
                    responses[i] += (-1) ** chosen.bit_count()
        for u, value in zip(profiles, responses):
            d = u[0]
            expected = 0 if any(u[2:]) else (-1) ** (d + 1) * comb(s, d)
            assert value == expected, (a, b, s, u, value, expected)
            tested += 1
        assert sum(map(abs, responses)) == 2 ** s
    return tested


if __name__ == "__main__":
    for profile in [(1, 1), (1, 1, 1), (2, 1, 1)]:
        audit(profile)
    print("full profiles", sum(response_example(a, b)
          for a in range(2, 7) for b in (a, a + 1)))
