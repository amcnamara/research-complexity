"""Exact checks of the two scans and the positive-query record probabilities."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt, prod


def subsets(edges):
    for n in range(len(edges)+1):
        for group in combinations(edges, n):
            yield set(group)


def cover(vertices, edges, k):
    # Pad a cover up to k if possible. This also tests nonminimal old covers.
    for group in combinations(sorted(vertices), min(k, len(vertices))):
        if all(x in group or y in group for x, y in edges):
            return set(group)
    return None


def observe(keys, f, k, reverse=False):
    """The keys identify labels. Only repeated keys use slot order to break ties."""
    vertices = range(len(keys))
    edges = list(combinations(vertices, 2))

    def priority(e):
        return tuple(sorted(keys[x] for x in e)), e

    edges.sort(key=priority, reverse=reverse)
    seen, matched = set(), set()
    for e in edges:
        if matched.isdisjoint(e):
            seen.add(e)
            if e in f:
                matched.update(e)
    if len(matched) > 2*k:
        return None
    first = frozenset(f & seen)
    quota = isqrt(k-1)+1
    z = matched.copy()
    sat = set()
    for h in sorted(matched, key=lambda x: (keys[x], x)):
        count = 0
        for e in edges:
            if h not in e or e in seen:
                continue
            x = sum(e)-h
            if x in z:
                continue
            seen.add(e)
            if e in f:
                z.add(x)
                count += 1
                if count == quota:
                    sat.add(h)
                    break
    second = frozenset((f & seen) - first)
    seen.update(e for e in edges if z.issuperset(e))
    positive = f & seen
    old = cover(z, positive, k)
    if old is None:
        return None
    rows = old | sat
    unseen = set(edges) - seen
    assert len(z) <= 2*k*(1+quota) and len(rows) <= k+k//quota
    assert all(not rows.isdisjoint(e) for e in positive | unseen)
    assert all(not sat.isdisjoint(e) for e in unseen)
    record = first, second, frozenset(positive-first-second)
    return record, z, seen, rows, len(rows-old)


def graphs():
    vertices = tuple(range(6))
    edges = list(combinations(vertices, 2))
    counts = Counter()
    for f in subsets(edges):
        for k, rev in [(1, False), (2, True), (3, False)]:
            counts['graphs'] += 1
            ans = observe(vertices, f, k, rev)
            if ans is None:
                assert cover(vertices, f, k) is None
                counts['rejected'] += 1
                continue
            rec, z, seen, rows, extra = ans
            counts['added'] += int(extra > 0)
            counts['unread'] += int(len(seen) < len(edges))
            # Replay from the positive record alone and with every unread edge present.
            assert observe(vertices, f & seen, k, rev) == ans
            assert observe(vertices, (f & seen) | (set(edges)-seen), k, rev) == ans
    assert counts['added'] and counts['unread'] and counts['rejected']
    print("six-label scans", dict(counts))


def records(a, pool, slots, k, reverse):
    """Count the probability of each label-sensitive record on iid extra slots."""
    distinguished = tuple(range(a))
    copies = range(a, a+slots)
    keys = tuple(range(a, a+pool))
    denominator_power = a*slots + a*(a-1)//2

    def required(labels):
        return {(u, v) for u, v in combinations(range(len(labels)), 2)
                if u < a and (v < a or u == 0 or (labels[v]+u) % 3)}

    actual = defaultdict(Counter)
    for draw in product(keys, repeat=slots):
        labels = distinguished+draw
        req = required(labels)
        for f in subsets(req):
            ans = observe(labels, f, k, reverse)
            if ans is None:
                continue
            rec, z, _, _, _ = ans
            fixed = tuple((i, labels[i]) for i in sorted(z) if i >= a)
            if any(draw.count(x) != 1 for i, x in fixed):
                continue
            other = tuple(labels[i] for i in copies if i not in z)
            actual[rec, fixed][other] += 2**(denominator_power-len(req))

    repeated, mass, active = 0, 0, 0
    for (rec, fixed), hist in actual.items():
        frozen = dict(fixed)
        rest = [i for i in copies if i not in frozen]
        r = len(rest)
        active += int(bool(fixed) and r >= 2)
        allowed = [x for x in keys if x not in frozen.values()]
        positive = set().union(*rec)
        base = None
        cost = {}
        for x in allowed or [None]:
            # Clone one ordinary label into every free slot. This reads off
            # the fixed exponent and the failure cost per copy of x.
            labels = distinguished+tuple(frozen.get(i, x) for i in copies)
            ans = observe(labels, positive, k, reverse)
            assert ans is not None and ans[0] == rec
            checked = ans[2] & required(labels)
            constant = sum(set(e).isdisjoint(rest) for e in checked)
            assert base is None or base == constant
            base = constant
            powers = {sum(i in e for e in checked) for i in rest}
            assert len(powers) == int(bool(rest))
            cost[x] = sum(powers)

        # Test every mixed draw, including active endpoints with repeated peers.
        for other in product(allowed, repeat=r):
            predicted = 2**(denominator_power-base-sum(cost[x] for x in other))
            assert hist[other] == predicted
            repeated += int(len(set(other)) < len(other))
        lhs = sum(hist.values())
        # Clear denominators in the independent product of means.
        assert lhs * 2**(a*r) == 2**(denominator_power-base) * sum(
            2**(a-cost[x]) for x in allowed)**r
        mass += lhs
    total = pool**slots * 2**denominator_power
    assert 0 < mass < total and repeated and active
    print("records, repeated draws, active with peers, counted mass / total",
          len(actual), repeated, active, mass, total)


if __name__ == '__main__':
    graphs()
    records(1, 5, 5, 1, False)
    records(2, 4, 4, 2, True)
