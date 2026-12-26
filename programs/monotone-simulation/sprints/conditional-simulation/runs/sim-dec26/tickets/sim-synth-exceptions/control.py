"""Finite controls for the positive local score and fixed-weight counting.

No graph-classification input or external files. All cases are generated here.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, e, log2


def local_scores():
    # Four positions and three labels. Obtain each optimum independently
    # from the eight candidate subsets of labels, including singleton loops.
    pairs = list(combinations(range(4), 2))
    masks = range(8)
    counts = Counter()
    for coloring in product((1, 2, 4), repeat=4):
        pair_colors = [coloring[i] | coloring[j] for i, j in pairs]
        for live in product((0, 1), repeat=4):
            size = [sum(live[i] for i in range(4) if coloring[i] & q)
                    for q in masks]
            for missing in range(1 << len(pairs)):
                raw = [h for h in range(6) if missing & (1 << h)]
                both = [h for h in raw if all(live[i] for i in pairs[h])]
                exact = []
                for q in masks:
                    edges = [pair_colors[h] for h in both
                             if pair_colors[h] & q == pair_colors[h]]
                    val = min(u.bit_count() for u in masks
                              if all(u & edge for edge in edges))
                    exact.append(size[q] - val)
                # At Q = all, compare the local identity to direct counts.
                terms = [size[7]]
                omit_loops = [size[7]]
                always_pay = [size[7]]
                never_pay = [size[7]]
                for h in raw:
                    sides = [size[coloring[i]] + exact[7 ^ coloring[i]]
                             for i in pairs[h]]
                    term = max(z - live[i] for i, z in zip(pairs[h], sides))
                    terms.append(term)
                    if pair_colors[h].bit_count() == 2:
                        omit_loops.append(term)
                    always_pay.append(max(sides) - 1)
                    never_pay.append(max(sides))
                    if h in both:
                        assert term == exact[7]
                        counts["tight"] += 1
                    else:
                        assert term >= exact[7]
                        counts["inactive"] += 1
                assert min(terms) == exact[7]
                counts["cases"] += 1
                counts["loop_loss"] += min(omit_loops) != exact[7]
                counts["inactive_charge"] += min(always_pay) != exact[7]
                counts["no_charge"] += min(never_pay) != exact[7]
    assert counts["cases"] == 81 * 16 * 64
    assert all(counts[k] > 0 for k in ("loop_loss", "inactive_charge", "no_charge"))
    print("local identity", dict(counts))


def moments():
    # Distribution of a single bucket. Each subset of the five positions
    # has integer mass scaled by (4a)^5. Include the covariance correction.
    pairs = list(combinations(range(5), 2))
    count = 0
    for mask in range(1, 1 << len(pairs)):
        edges = [p for i, p in enumerate(pairs) if mask & (1 << i)]
        deg = Counter(i for p in edges for i in p)
        adjacent = sum(d * (d - 1) for d in deg.values())
        m = len(edges)
        for a in range(max(deg.values()), 5):
            b = 4 * a
            s1 = s2 = 0
            for sample in range(32):
                mass = (b - 1) ** (5 - sample.bit_count())
                x = sum(1 for i, j in edges if sample >> i & sample >> j & 1)
                s1 += x * mass
                s2 += x**2 * mass
            assert s1 == m * b**3
            assert s2 == s1 + adjacent * b**2 + (m * (m - 1) - adjacent) * b
            assert 2 * (s2 * b**5 - s1**2) <= 3 * s1 * b**5
            count += 1
    print("bucket variance", count)


def layers():
    # Compare the defect bound to exact hypergeometric counts. Here e0
    # is a number of defects. Use an arbitrary subset of K+delta positions.
    count = 0
    for v in range(6, 26):
        n = comb(v, 2)
        k0 = comb((v + 1) // 2, 2)
        for w in range((n + 2) // 3, (2 * n) // 3 + 1):
            reference = comb(n - k0, w - k0)
            assert 3 * (w - k0) <= 2 * (n - k0)
            for delta in sorted({1, v, (n - k0) // 2, n - k0}):
                positions = k0 + delta
                actual = mult = 0
                for e0 in range(min(delta, 11) + 1):
                    choices = comb(positions, e0)
                    rest = w - positions + e0
                    mult += choices
                    if rest >= 0:
                        actual += choices * comb(n - positions, rest)
                    assert actual * (n - k0)**(delta - e0) <= (
                        mult * reference * (w - k0)**(delta - e0))
                    count += 1
    print("fixed-weight counts", count)


def constants():
    # Conservative dyadic choices for the two entropy comparisons.
    beta = log2(3 / 2)
    c = 256
    for j in range(20, 110):
        delta = 2.0 ** -j
        eta = delta**2
        assert c * delta < 1 / 4 and eta < delta / 2
        assert c * delta * log2(e / (c * delta**2)) < beta / 8
        assert eta * log2(e / eta) < beta * delta / 8
    print("dyadic entropy samples", 90)


if __name__ == "__main__":
    local_scores()
    moments()
    layers()
    constants()
