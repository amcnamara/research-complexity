"""Exact capped occupancy and simultaneous fresh-pair checks."""
from collections import Counter
from fractions import Fraction
from math import comb
from random import Random


def tail_counts(loads, draws):
    # Count subsets by sample size and number of repeat draws.
    dp = Counter({(0, 0): 1})
    for size in loads:
        step = Counter()
        for (t, loss), ways in dp.items():
            for j in range(min(size, draws - t) + 1):
                step[t + j, loss + max(0, j - 1)] += ways * comb(size, j)
        dp = step
    counts = [dp[draws, i] for i in range(draws + 1)]
    assert sum(counts) == comb(sum(loads), draws)
    return counts


def probability_checks():
    tests = 0
    for d in [16, 17, 21, 35, 48, 53, 67]:
        for bins in [d//2 - 1, d//2, d, d + 3]:
            n = bins * 5
            base = [5] * bins
            unequal = [0, 2, 6, 12] + base[4:]
            a, b = [tail_counts(x, d//2) for x in (base, unequal)]
            for cap in range(1 + d//8):
                assert sum(b[:cap+1]) <= sum(a[:cap+1])
                prob = Fraction(sum(a[:cap+1]), comb(n, d//2))
                # Stronger finite sum using the actual number of risky steps.
                steps = d//2 - (d+3)//4
                assert steps * d * prob <= 32 * bins * (cap+1)
                assert d*d*prob <= 256 * bins * (cap+1)
                tests += 1
    return tests


def loss(mapping, labels):
    return len(labels) - len({mapping[x] for x in labels})


def force():
    rng = Random(37)
    counts = Counter()
    for d in (16, 17, 31, 48, 63, 80):
        n = 8*d
        for _ in range(128):
            labels = set(rng.sample(range(n), d//2))
            family = []
            for i in range(rng.randrange(1, 10)):
                bins = rng.randrange(d//2, 2*d+1)
                mapping = [rng.randrange(bins) for _ in range(n)]
                if i % 2 == 0:  # Include maps injective on the starting sample.
                    for j, x in enumerate(sorted(labels)):
                        mapping[x] = j
                family.append((mapping, rng.randrange(d//8+1)))
            survivors = [(f,s) for f,s in family if loss(f,labels) <= s]
            cost = sum(1+s for f,s in survivors)
            if 4*cost > d:
                counts["over budget"] += 1
                continue
            counts["forced"] += 1
            for f, cap in survivors:
                for _ in range(cap+1):
                    seen = {}
                    for x, y in enumerate(f):
                        if x in labels:
                            continue
                        if y in seen:
                            labels.update([x, seen[y]])
                            break
                        seen[y] = x
                    else:
                        raise AssertionError("missing pair")
            assert len(labels) <= d
            assert all(loss(f,labels) > s for f,s in family)
    assert counts["forced"] and counts["over budget"]
    return counts


if __name__ == "__main__":
    print("finite tails", probability_checks())
    print("half samples", dict(force()))
