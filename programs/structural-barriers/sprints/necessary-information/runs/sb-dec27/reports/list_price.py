"""Finite controls for list_price.md. No external packages required."""

from fractions import Fraction as F
from itertools import combinations, product


def partitions(k, prefix=(0,)):
    if len(prefix) == k:
        yield prefix
    else:
        for i in range(max(prefix) + 2):
            yield from partitions(k, prefix + (i,))


def masks(k):
    for size in range(1, k + 1):
        for chosen in combinations(range(k), size):
            yield chosen, (-1) ** (size + 1)


def check_list_union(k, d, s):
    # The first strip uses distinct names. Each of the two other strips
    # and the priority array may identify any subset of its own indices.
    groups = list(partitions(k))
    parts = list(masks(k))
    counts = [[len({g[i] for i in mask}) for mask, _ in parts] for g in groups]
    hit = d / s**3
    assert hit <= 1
    powers = [s**i for i in range(3 * k + 1)]
    priority = [hit**i for i in range(k + 1)]
    threshold = (1 - (1 - s) ** k) * d / s
    minimum = F(1)
    for a, b, c in product(counts, repeat=3):
        # Exact inclusion-exclusion using the number of independent factors.
        union = sum(sign * powers[len(mask) + a[j] + b[j]] * priority[c[j]]
                    for j, (mask, sign) in enumerate(parts))
        assert union >= threshold
        minimum = min(minimum, union)
    assert minimum == threshold
    return len(groups)**3


def check_joint_reader():
    # Arbitrary joint outputs on two positions drawn with replacement
    # from a two-letter list. Check also a position repeated twice.
    words = list(product(range(2), repeat=2))
    pairs = list(combinations(range(len(words)), 2))
    tested = 0
    for rule in product(words, repeat=len(words)):
        for budget in (0, 1):
            ok = []
            for table in words:
                ok.append({j for j, xs in enumerate(words)
                           if sum(table[x] != r for x, r in zip(xs, rule[j])) <= budget})
            for i, j in pairs:
                overlap = ok[i] & ok[j]
                assert all(sum(words[i][x] != words[j][x] for x in words[k])
                           <= 2 * budget for k in overlap)
            tested += 1
    return tested


if __name__ == "__main__":
    d, s = F("0.55199"), F(5, 6)
    assert d / s == F("0.662388")
    print("Threshold:", d / s, float(d / s))
    print("Sharing patterns:", sum(check_list_union(k, d, s) for k in range(1, 5)))
    print("Joint reader and budget pairs:", check_joint_reader())
