"""Exact adverse checks for the density and thinning calculations in direct.md."""
from fractions import Fraction as F
from itertools import product
from math import prod


def marginals():
    # Non-product, nonsymmetric and sparse tables are allowed. Compare the
    # square of the bias sum with 2 * width * log(max / mean) using a rational
    # lower bound on the log from the first four terms of 2 atanh(z).
    bits = list(product((0, 1), repeat=3))
    trials = charges = 0
    for table in product(range(3), repeat=8):
        weight = sum(table)
        if not weight:
            continue
        trials += 1
        maximum = 8 * max(table)
        assert maximum * sum(t != 0 for t in table) >= 8 * weight
        bias = [abs(sum(t * (2 * x[i] - 1) for t, x in zip(table, bits))) for i in range(3)]
        z = F(maximum - weight, maximum + weight)
        log_lb = 2 * sum(z**k / k for k in (1, 3, 5, 7))
        assert F(sum(bias)**2, weight**2) <= 6 * log_lb
        for mode in product(range(3), repeat=3):
            # 0 absent, 1 light, 2 heavy. Marginalize every absent position.
            live = [i for i, v in enumerate(mode) if v]
            light = [i for i, v in enumerate(mode) if v == 1]
            heavy = mode.count(2)
            repeats = max(len(light) - 1, 0)
            bins = [0] * (1 << len(live))
            for t, x in zip(table, bits):
                bins[sum(x[i] << j for j, i in enumerate(live))] += t
            # After normalization, each entry is bin * (2^a / weight).
            cost = max(bins) if len(live) <= 1 else sum(bins)
            charge = F(cost * len(bins), weight)
            bound = 4 ** (heavy + repeats) * prod(F(weight + bias[i], weight) for i in light)
            assert charge <= bound
            charges += 1
    print("nonzero tables and marginal charges", trials, charges)


def repeats(groups, selected):
    seen = set()
    repeated = set()
    for i in selected:
        if groups[i] in seen:
            repeated.add(i)
        seen.add(groups[i])
    return repeated


def joint_exposure():
    # Five light hits, four medium factors. A retained factor reveals a single
    # raw bit of its own role. Other factors can reveal most remaining bits.
    # Nominal rate is 1/64, with r=16, theta=1/16. Count all masks exactly.
    r, n, k = 16, 5, 4
    denom = 64**k
    outcomes = list(product(range(2), repeat=k))
    weights = [63 ** (k - sum(mask)) for mask in outcomes]
    assert sum(weights) == denom
    trials = kept_pairs = shared = 0
    for groups in product(range(k), repeat=n):
        reads = []
        for i, j in enumerate(groups):
            row = [0] * k
            rest = [q for q in range(k) if q != j]
            row[j] = 1
            row[rest[i % 3]] = 10
            row[rest[(i + 1) % 3]] = 5
            assert sum(row) == r
            reads.append(row)
        old = repeats(groups, range(n))
        if any(groups.count(j) >= 3 for j in range(k)):
            shared += 1
        expected = 0
        joint = [0] * n
        for mask, mass in zip(outcomes, weights):
            live = [i for i, j in enumerate(groups)
                    if mask[j] and sum(a * b for a, b in zip(mask, reads[i])) <= 2]
            new = repeats(groups, live)
            for i in live:
                first = groups.index(groups[i])
                if first in live:
                    joint[i] += mass
                    if i in old:
                        assert i in new
                        kept_pairs += 1
            # Bias weights in sixths, and two units per repeat.
            expected += mass * (sum(i + 1 for i in live) + 12 * len(new))
        assert min(joint) * 128 >= denom
        assert expected * 128 >= denom * (sum(range(1, n + 1)) + 12 * len(old))
        trials += 1
    print("groupings, shared anchors, surviving repeat pairs", trials, shared, kept_pairs)


def conditional_labels():
    # Each side reads the other pair's complete addresses. Unretained labels
    # can depend on free addresses. Marginalizing them before conditioning
    # is essential. Both label weights and the favored location vary.
    words = list(product(range(4), repeat=4))
    comparisons = 0
    differences = 0
    for side in (0, 1):
        for exposed in product(range(4), repeat=2):
            total = injective = mass = good = F(0)
            for addr in words:
                pairs = addr[:2], addr[2:]
                if pairs[1-side] != exposed:
                    continue
                probs = [F(1 + (a + 2*b) % 3, 4) for a, b in pairs[::-1]]
                fav = 2*side + (exposed[0] + exposed[1]) % 2
                locs = [x for x in pairs[side] if x // 2 == side]
                for labels in product(range(2), repeat=2):
                    p = prod(q if bit else 1-q for q, bit in zip(probs, labels))
                    cost = F(3, 2) ** (labels[side] * locs.count(fav))
                    if labels[side] and len(locs) == 2:
                        cost *= 4
                    total += p * cost
                    mass += p
                    if len(set(addr)) == 4:
                        injective += p * cost
                        good += p
            # Independent counts of the two unread addresses after fixing
            # just this side's label. One favored and one other location.
            q = F(1 + (exposed[0] + 2*exposed[1]) % 3, 4)
            predicted = (1-q) + q * (2**2 + 2*2*F(5, 2) + 4*F(5, 2)**2) / 16
            assert mass == 16 and total / mass == predicted
            if good and injective / good != predicted:
                differences += 1
            comparisons += 1
    assert differences
    print("conditional laws and changes under injectivity", comparisons, differences)


if __name__ == "__main__":
    marginals()
    joint_exposure()
    conditional_labels()
