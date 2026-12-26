"""Finite checks of the deterministic replacement in combinations.md.

The small support sets use three disjoint positions as a test threshold. The
asymptotic tail estimates use the larger threshold specified in the proof.
Bit masks represent whole truth tables, so a bitwise comparison checks all
raw inputs at once.
"""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from math import comb
from fractions import Fraction


def local_checks():
    m = 5
    rows = range(1 << m)
    all_rows = (1 << len(rows)) - 1
    var = [sum(1 << x for x in rows if x & (1 << i)) for i in range(m)]
    terms = [0, all_rows, *var]
    for x, y in combinations(var, 2):
        terms.extend((x & y, x | y))
    support = {
        f: sum(1 << i for i in range(m) if any(
            ((f >> x) ^ (f >> (x ^ (1 << i)))) & 1 for x in rows))
        for f in terms
    }
    stats = Counter()

    def count_at_least(data, threshold):
        return sum(1 << x for x in rows
                   if sum((f >> x) & 1 for f in data) >= threshold)

    def true_gate(data):
        # Zero below weight 1, one above weight 2, first bit inside.
        return (count_at_least(data, 1) & data[0]) | count_at_least(data, 3)

    def replace(data, bound):
        selected = []
        used = 0
        for i, f in enumerate(data):
            mask = support[f]
            if mask and not (used & mask):
                selected.append(i)
                used |= mask
        if len(selected) >= 3:
            stats["packings"] += 1
            measured = [data[i] for i in selected[:3]]
            rest = [f for i, f in enumerate(data) if i not in selected[:3]]
            low = all_rows ^ count_at_least(measured, 2)
            high = count_at_least(measured, 3)
            # A proxy at surplus weight plus one for the weight-1 lower cut.
            proxy = count_at_least(rest, 0)
            for a in range(len(data) + 1):
                # Compare every cut, including nonconstant proxies.
                proxy_a = count_at_least(rest, a - 1)
                answer = (count_at_least(data, a) & data[0]) | count_at_least(data, a + 2)
                assert not (low & answer & ~proxy_a)
                assert not (high & proxy_a & ~answer)
                stats["cuts"] += 1
        elif not used:
            stats["constants"] += 1
            proxy, low, high = true_gate(data), all_rows, all_rows
        else:
            stats["covers"] += 1
            proxy, low, high = 0, all_rows, all_rows
            for assignment in rows:
                if assignment & ~used:
                    continue
                restricted = []
                for f in data:
                    table = sum(1 << x for x in rows
                                if (f >> ((x & ~used) | assignment)) & 1)
                    assert support[table].bit_count() < bound
                    restricted.append(table)
                child, sparse, dense = replace(restricted, bound - 1)
                include = sum(1 << x for x in rows if (x & assignment) == assignment)
                proxy |= include & child
                low &= sparse
                high &= dense
        truth = true_gate(data)
        assert not (low & truth & ~proxy)
        assert not (high & proxy & ~truth)
        for i in range(m):
            assert not (proxy & ~var[i] & ~(proxy >> (1 << i)))
        return proxy, low, high

    for data in combinations_with_replacement(terms, 3):
        replace(data, 2)
        stats["root_inputs"] += len(rows)
    # A hit on surplus positions must be included in the proxy.
    for offset in range(3):
        data = tuple(var[offset:] + var[:offset])
        replace(data, 1)
    print("Local replacements", dict(stats))


def full_scale():
    # Exact lower-tail check at the actual packing size, for the worst
    # independent activation probability 2^(-b).
    cases = 0
    for r in range(1, 6):
        for scale in range(1, 7):
            size = (1 << (r + 4)) * scale
            p = Fraction(1, 1 << r)
            mass = (1 - p)**size
            total = 0
            for j in range(8 * scale):
                total += mass
                mass *= (size - j) * p / ((j + 1) * (1 - p))
            assert total < Fraction(1, 4**scale)
            assert comb(size, scale) * Fraction(1, 8 * (1 << (r + 4)))**scale < Fraction(1, 2**scale)
            cases += 1
    print("Exact tails", cases)


if __name__ == "__main__":
    assert __debug__
    local_checks()
    full_scale()
