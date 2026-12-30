"""Exact small tests for changes of crossing count and column projection."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, prod
from random import Random

from penalty import matchings


def endpoints(m):
    return frozenset(v for e in m for v in e)


def crossings(m, u):
    return sum((a in u) != (b in u) for a, b in m)


def check(m):
    # n=12, t=5, slice b=8. Independent of the asymptotic parameters.
    rows = [frozenset(u) for u in combinations(range(12), 5)]
    q1 = {u for u in rows if crossings(m, u) == 1}
    q3 = {u for u in rows if crossings(m, u) == 3}
    first = Counter()
    third = Counter()
    sliced = Counter()
    for old, i, j, k in permutations(m, 4):
        for x in j:
            first[frozenset((*old, *i, x))] += 1
        for x, y, z in product(i, j, k):
            third[frozenset((*old, x, y, z))] += 1
    for s in combinations(m, 4):
        support = endpoints(s)
        for u in combinations(support, 5):
            if crossings(s, u) == 3:
                sliced[frozenset(u)] += 1
    for law, expected in ((first, q1), (third, q3), (sliced, q3)):
        assert set(law) == expected and len(set(law.values())) == 1
    # The next row given this final matching: every q1 row permits exactly
    # one frozen pairing within m. All continuations have the same count.
    for u in q1:
        frozen = {e for e in m if set(e) & u}
        assert len(frozen) == 3 and len(endpoints(frozen)-u) == 1
    return len(q1), len(q3)


def projection_test():
    # All extensions on ten vertices for a non-product column family.
    groups = defaultdict(set)
    num = 0
    for m in matchings(tuple(range(10))):
        if sum(x*y for x, y in m) % 3 == 1:
            continue
        num += 1
        for s in combinations(m, 3):
            groups[endpoints(s), frozenset(s)].add(m)
    checked = 0
    multiplicities = Counter()
    for (w, inner), extensions in groups.items():
        multiplicities[len(extensions)] += 1
        for u in combinations(w, 3):
            assert all(crossings(m, u) == crossings(inner, u) for m in extensions)
            checked += 1
    assert len(multiplicities) > 1 and max(multiplicities) > 1
    # Relative entropy of unordered sampled submatchings versus uniform:
    # check exp(total * D) <= (all-columns / selected-columns)^total.
    total = num*comb(5, 3)
    size = comb(10, 6)*15
    lhs = (size*num)**total * prod(k**(k*f) for k, f in multiplicities.items())
    rhs = (total*945)**total
    assert lhs <= rhs
    return checked, sorted(multiplicities.items())


if __name__ == "__main__":
    sample = Random(3).sample(list(matchings(tuple(range(12)))), 40)
    assert {check(m) for m in sample} == {(120, 480)}
    print("40 K12 columns, uniform 120 one-crossing and 480 three-crossing rows")
    print("K10 projected rows checked and extension multiplicities", projection_test())
