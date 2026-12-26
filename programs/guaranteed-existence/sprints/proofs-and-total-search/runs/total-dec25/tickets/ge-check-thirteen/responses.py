"""Seven-label signed tests. The Walsh transform evaluates every orientation
of a fixed comparison set. Direct sums reinsert unread literals separately.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial

from expose import Table
from ranks import arrays


M = 7
DEN = factorial(M)
T = Table(M)
_, weights, _ = arrays(M, 2)
orders = list(permutations(range(M)))  # rank vector indexed by label


def transform(v):
    v = v.copy()
    stride = 1
    while stride < len(v):
        for i in range(0, len(v), stride*2):
            for j in range(i, i+stride):
                x, y = v[j], v[j+stride]
                v[j], v[j+stride] = x+y, x-y
        stride *= 2
    return v


def parity(mask):
    return (-1)**mask.bit_count()


def test(name, req, K):
    support = sorted({tuple(sorted(pair)) for pair in req})
    assert len(req) == len(support)
    n = 1 << len(support)
    target = sum(1 << i for i, (x, y) in enumerate(support) if (y, x) in req)
    projected = [sum(1 << i for i, (x, y) in enumerate(support) if r[x] > r[y])
                 for r in orders]
    raw, walsh = {}, {}

    def values(D):
        if D is None:
            D = frozenset()
        if D not in raw:
            v = [0]*n
            for r, orientation in zip(orders, projected):
                v[orientation] += weights[tuple(sorted(r[x] for x in D))]
            raw[D] = v
            walsh[D] = transform(v)
        return raw[D], walsh[D]

    bits = [T.edge[edge] for edge in support]
    total = sum(bits)
    S = next(s for s in T.subsets if not total & ~T.hit[s])
    records = Counter()
    coefficients = []
    for mask in range(n):
        coins = sum(b for i, b in enumerate(bits) if mask >> i & 1)
        read, known, D, _ = T.record(coins, K)
        if len(S) <= K:
            assert D is not None and len(D) <= len(S)
        if D is not None:
            assert not (known | (total & ~read)) & ~T.hit[D]
        records[read, known, D] += 1
        coefficients.append(values(D)[1][mask])
    response = transform(coefficients)
    assert sum(response) == DEN*n
    if len(S) <= 2:
        assert response == [x*n for x in values(S)[0]]

    def compress(edges):
        return sum(1 << i for i, b in enumerate(bits) if edges & b)

    def direct(D, signs, literals):
        return sum(x * parity((u ^ target) & signs)
                   for u, x in enumerate(values(D)[0])
                   if x and not (u ^ target) & literals)

    selected = reference = mixed = 0
    for (read, known, D), multiplicity in records.items():
        signs, literals = compress(known), compress(total & ~read)
        assert multiplicity == 1 << literals.bit_count()
        observed = direct(D, signs, literals)
        baseline = direct(S, signs, literals)
        selected += multiplicity*observed
        reference += multiplicity*baseline
        mixed += (observed != baseline)
    assert selected == response[target]
    assert reference == n*values(S)[0][target] == 0
    value = Fraction(selected, DEN*n)
    print(name, "K", K, "cover", len(S), "records", len(records),
          "disagree", mixed, "signed response", value)
    return value

def star(v):
    return [(v, w) for w in range(M) if w != v]


def cycle(a, b, c):
    return [(a, b), (b, c), (c, a)]


def private_tests():
    # A transitive order or one reversed skip edge in consecutive ranks.
    for m in range(3, 8):
        unique = set()
        for rank in permutations(range(m)):
            for i in range(-1, m-2):
                def wins(v, w):
                    return (rank[v] < rank[w]) != ({rank[v], rank[w]} == {i, i+2})
                sources = [v for v in range(m)
                           if all(wins(v, w) for w in range(m) if w != v)]
                cyclic = [(a, b, c, wins(a, b)) for a, b, c in combinations(range(m), 3)
                          if wins(a, b) == wins(b, c) == wins(c, a)]
                assert len(sources) == int(i != 0) and len(cyclic) == int(i >= 0)
                if i <= 0:
                    unique.update([*sources, *cyclic])
        assert len(unique) == m + m*(m-1)*(m-2)//3
        print("isolated witnesses", m, len(unique))


if __name__ == "__main__":
    private_tests()
    t = cycle(0, 1, 2)
    for K in (2, 3):
        assert test("triangle", t, K) == 0
        assert test("two rows", t + [(0, 3), (4, 1), (1, 5), (6, 0)], K) == 0
        test("incident", t + [(3, 0), (1, 4), (2, 5), (2, 6)], K)
        disjoint = t + [(3, 4), (6, 5)]
        before = test("disjoint", disjoint, K)
        corrections = [test("disjoint and star " + str(v),
                            disjoint + [pair for pair in star(v) if pair not in disjoint], K)
                       for v in (3, 6)]
        print("disjoint after deletion", before-sum(corrections))
        test("cycles", t + cycle(3, 4, 5) + [(2, 3), (4, 1)], K)
        assert test("star", star(6), K) == 0
        assert test("star plus edge", star(6) + [(0, 4)], K) == 0
        long_value = test("long refinement", star(6) + [(0, 1), (2, 3), (4, 5)], K)
        if K == 3:
            assert long_value == Fraction(-29, 512)
            assert before == Fraction(-7, 32)
            assert corrections == [Fraction(61, 3072), Fraction(-209, 3072)]
            assert before-sum(corrections) == Fraction(-131, 768)
        hits = [test("triangle and star " + str(v), t + star(v), K)
                for v in range(3, M)]
        print("after deletion", -sum(hits))
