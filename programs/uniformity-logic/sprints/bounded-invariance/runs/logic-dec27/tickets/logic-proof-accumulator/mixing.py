"""Finite consistency checks for mixing.md and diagonal.md, stdlib only."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


def weighted_walk():
    # Three different partitions, with a nonuniform original distribution.
    law = tuple(Fraction(n, 15) for n in (2, 5, 3, 4, 1))
    partitions = [(0, 0, 1, 1, 0), (0, 1, 0, 1, 1), (0, 0, 0, 1, 1)]
    def transition(part, i, j):
        if part[i] != part[j]:
            return 0
        return law[j] / sum(p for k, p in enumerate(law) if part[k] == part[i])

    def weight(xs, parts):
        q = law[xs[0]]
        for u, v, part in zip(xs, xs[1:], parts):
            q *= transition(part, u, v)
        return q

    joint = {}
    for xs in product(range(5), repeat=4):
        q = weight(xs, partitions)
        assert q == weight(xs[::-1], partitions[::-1])
        if q:
            joint[xs] = q
    assert sum(joint.values()) == 1
    checks = 0
    for i, part in enumerate(partitions, 1):
        for side in (0, 1):
            grouped = defaultdict(Counter)
            for xs, q in joint.items():
                known = xs[:i] if side == 0 else xs[i:][::-1]
                grouped[known][xs[i] if side == 0 else xs[i-1]] += q
            for known, row in grouped.items():
                for j in range(5):
                    assert row[j] / row.total() == transition(part, known[-1], j)
                    checks += 1
    return len(joint), checks


def subset_bound():
    # At each cut, keep one coordinate and refresh all others independently.
    # Check the first-selection product for a fixed set of three labels.
    vectors = list(product(range(3), repeat=3))
    groups = [{i: [v for v in vectors if v[k] == i] for i in range(3)} for k in (0, 2)]
    freq = Counter()
    for u in vectors:
        for v in groups[0][u[0]]:
            for w in groups[1][v[2]]:
                seq = (u, v, w)
                first = tuple(next((j for j in range(3) if seq[j][i] == 0), 3)
                              for i in range(3))
                freq[first] += 1
    for pattern, count in freq.items():
        # No new selection is possible on a held coordinate.
        assert pattern[0] != 1 and pattern[2] != 2
        assert count * 3 ** sum(t < 3 for t in pattern) <= freq.total()
    # Individually uniform coordinates can coincide perfectly.
    assert Fraction(1, 3) > Fraction(1, 3) ** 3
    return freq.total(), len(freq)


def fields():
    # Fixed support alone can miss the answer on a triple.
    pairs = tuple(product(range(2), repeat=2))
    def full_support(mask):
        return all(any(pair[side] == i for j, pair in enumerate(pairs)
                       if mask >> j & 1) for side in (0, 1) for i in range(2))
    rels = [m for m in range(16) if full_support(m)]
    conflicts = 0
    for x, y, j in product(rels, rels, range(4)):
        if x >> j & 1 and not (y >> j & 1):
            conflicts += 1
            assert x != y
    assert conflicts
    # An interval may disappear and restart unless its timestamps agree.
    broken = tied = 0
    for order in permutations(range(4)):
        lo, hi = sorted(order[:2])
        for left in range(lo+1):
            for end in range(lo, 4):
                for start in range(hi+1):
                    for right in range(hi, 4):
                        active = set(range(left+1, end+1)) | set(range(start+1, right+1))
                        needed = set(range(lo+1, hi+1))
                        if (left, end) == (start, right):
                            tied += 1
                            assert needed <= active
                        elif not needed <= active:
                            broken += 1
    assert broken and tied
    return conflicts, broken, tied


def turns(row):
    return sum(x != y for x, y in zip(row, row[1:]))


def banks():
    # Exhaust every prefix subset of a four-bank instance with three keys each.
    # Compute the minimum number of repeated keys covering all opposite edges
    # by enumerating, per adjacent pair, which side of each bipartition pays.
    counts = 0
    for early in product((0, 1), repeat=12):
        medians = [sum(early[i:i+3]) >= 2 for i in range(0, 12, 3)]
        differing = [i for i in range(3) if medians[i] != medians[i+1]]
        for payer in product((0, 1), repeat=len(differing)):
            fixed = set()
            for i, side in zip(differing, payer):
                b = i + side
                fixed.update(v for v in range(3*b, 3*b+3) if early[v] == medians[b])
            assert 3*turns(medians) <= 4*len(fixed)
            counts += 1
    return counts


def freeze():
    # Three lanes, four rounds, two sites each. Exhaust all balanced freezes
    # with at most three changes in natural order.
    rounds = lanes = cases = 0
    for k in range(1, 4):
        for splits in combinations(range(1, 24), k):
            bits = [sum(t <= i for t in splits) % 2 for i in range(24)]
            if sum(bits) != 12:
                continue
            n = sum(all(bits[j:j+6]) for j in range(0, 24, 6))
            assert n >= 2-k
            rounds += n
            for lane in range(3):
                assert sum(all(bits[j:j+2]) for j in range(2*lane, 24, 6)) >= n
                lanes += 1
            cases += 1
    # Small nontrivial instance of the two-order obstruction. For each site
    # order, test all its prefixes against natural and permuted order.
    pi = (0, 3, 1, 5, 2, 4)
    natural = range(6)
    def changes(xs, selected):
        return turns([v in selected for v in xs])
    lower = min(max(changes(order, sub) for order in (natural, pi))
                for sub in combinations(natural, 3))
    assert lower >= 2
    for order in permutations(natural):
        sub = order[:3]
        for local in (order, order[::-1]):
            cut = set(local[:3])
            assert cut == set(sub) or not cut.intersection(sub)
            assert max(changes(natural, sub), changes(pi, cut)) >= lower
    return cases, rounds, lanes, 2*factorial(6), lower


def flags():
    # A tiny frame has two possible histories x, each with one matching mark.
    # A separate table certifies the production data. An empty production
    # table makes a matching-mark check unsafe on an invented proof.
    unsafe = safe = changed = 0
    for data, marks, x in product(range(4), range(4), range(2)):
        has_witness = bool(data & marks)
        filter_ok = bool(data >> x & 1)
        false = bool(marks >> x & 1)
        if not has_witness:
            unsafe += false
            assert not (filter_ok and false)
            safe += 1
        # A correct flag for the wrong proof cannot bind a release.
        own = not (filter_ok and false)
        other = not (data & marks & (1 << (1-x)))
        if other and not own:
            changed += 1
    assert changed and unsafe
    return safe, unsafe, changed


if __name__ == "__main__":
    for test in (weighted_walk, subset_bound, fields, banks, freeze, flags):
        print(test.__name__, test())
