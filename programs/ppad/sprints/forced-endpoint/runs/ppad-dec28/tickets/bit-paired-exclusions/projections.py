"""Exact counts for grouped projections, missing pairs and moving supports."""
from itertools import combinations, permutations, product
from math import comb
from random import Random


def projections():
    rng = Random(904)
    k = 5
    records = list(permutations(range(k), 3))
    # Two named records. All uninspected records give the same multiplier.
    words = [x+y for x, y in product(records, repeat=2)]
    slots = list(combinations(range(6), 2))
    strict = extra = total = 0
    for j in range(1, 65):
        group = [rng.choice(words) for _ in range(j)]
        group.extend(group[:3])
        allows = {(i, r): {(x[i], x[r]) for x in group} for i, r in slots}

        def accepts(x):
            return all((x[i], x[r]) in allows[i, r] for i, r in slots)

        assert all(accepts(x) for x in group)
        exact = sum(map(accepts, words))
        restricted = sum(x[:2] in allows[0, 1] and x[3:5] in allows[3, 4] for x in words)
        assert restricted == len(allows[0, 1])*len(allows[3, 4])*(k-2)**2
        assert len(set(group)) <= exact <= restricted
        strict += exact < restricted
        extra += exact > len(set(group))
        total += exact
    assert min(strict, extra) > 0
    print("full projection counts, strict row bound, extra words", total, strict, extra)


def colors():
    # Each symbol's absence under a fixed color is a function of disjoint indices.
    symbols = list(permutations(range(3), 2))
    rows = symbols[:5]+symbols[:2]+symbols[:1]
    miss = [0]*len(symbols)
    together = [[0]*len(symbols) for _ in symbols]
    n = 2**len(rows)
    for color in product(range(2), repeat=len(rows)):
        got = {x for x, j in zip(rows, color) if not j}
        missing = [i for i, x in enumerate(symbols) if x not in got]
        for i in missing:
            miss[i] += 1
            for j in missing:
                together[i][j] += 1
    for i, x in enumerate(symbols):
        assert miss[i]*2**rows.count(x) == n
        for j in range(i):
            assert together[i][j]*n == miss[i]*miss[j]
    print("colorings", n, "missing by symbol", miss)


def supports():
    k = 6
    labels = range(k)
    edges = [(0, 1), (2, 3)]
    for s in range(k+1):
        sets = list(map(set, combinations(labels, s)))
        cnt = sum(all(not {a, b} <= u for a, b in edges) for u in sets)
        assert cnt == comb(k, s)-2*comb(k-2, k-s)+comb(k-4, k-s)
        for f in range(k+1):
            assert sum(not set(range(f)) & u for u in sets)*comb(k, f) == comb(k-s, f)*len(sets)
    # Exact number of passing prints on the first slots for shorter alphabets.
    n = 4
    words = list(product(range(n), repeat=n))
    count = bound = 0
    for pred in words:
        via_clause = sum(all(pred[i] != c or succ[c] >= 2
                             for i, c in product(range(n), repeat=2)) for succ in words)
        via_image = sum(not ({succ[c] for c in pred} & {0, 1}) for succ in words)
        assert via_clause == via_image == 2**len(set(pred))*n**(n-len(set(pred)))
        count += via_clause
    for u in product(range(n), repeat=2*n):
        bound += all(not {a, b} <= set(u) for a, b in edges)
    assert bound <= 2**len(edges)*(n-len(edges))**(2*n)
    print("passing images, passing matchings, total", count, bound, n**(2*n))


if __name__ == "__main__":
    projections()
    colors()
    supports()
