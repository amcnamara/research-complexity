"""Test first-difference addresses, guessed bits and public selection."""
from itertools import combinations, permutations, product
from math import factorial

def sub(x, y):
    return x & y == x

def pairs(limit):
    return [(x, y) for x in range(limit) for y in range(limit) if sub(x, y)]

def rows():
    b, n = 3, 5
    length, words = 1 << b, 1 << n
    types = list(product((0, 1), repeat=b))
    subset = [3, 6, 12]
    superset = [7, 14, 28]
    guard = [w.bit_count() >= 3 for w in range(words)]
    assert all(sub(x, y) for x, y in zip(subset, superset))
    assert all(guard[words-1-(1 << i)] and not guard[1 << i] for i in range(n))
    def row(t, i, z, w):
        h = (not sub(w, superset[i])) if t[i] else sub(subset[i], w)
        for j in reversed(range(i)):
            a = z >> (b-1-j) & 1
            h = (a or h) if t[j] else (a and h)
        return h
    def target(t, p, z, w):
        return p.bit_count() >= 2 or any((p >> i & 1) and row(t, i, z, w)
                                         for i in range(b))
    def guess(t, i, z, w, one):
        # Two frozen branch replies at an arbitrary data point of the isolated row.
        def site(v):
            h = target(t, 1 << i, z, v)
            return guard[v] and h, guard[v] or h
        if one:
            ans = any((w >> j & 1) and site(1 << j)[1] for j in range(n))
        else:
            ans = all((w >> j & 1) or site(words-1-(1 << j))[0] for j in range(n))
        return site(0)[1] or (site(words-1)[0] and ans)
    truth = {(t, p, z, w):target(t, p, z, w)
             for t, p, z, w in product(types, range(length), range(length), range(words))}
    checks = wrong = 0
    for t, z, w in product(types, range(length), range(words)):
        guessed = [[guess(t, i, z, w, v) for v in (0, 1)] for i in range(b)]
        for p, g in product(range(length), types):
            ans = p.bit_count() >= 2 or any((p >> i & 1) and guessed[i][g[i]]
                                             for i in range(b))
            checks += 1
            if ans != truth[t, p, z, w]:
                wrong += 1
                assert p.bit_count() == 1 and t[p.bit_length()-1] != g[p.bit_length()-1]
    assert wrong > 0
    print("estimated types", checks, "errors confined to one wrong bit", wrong)
    tests = drops = anchors = 0
    for t, other in combinations(types, 2):
        j = next(i for i in range(b) if t[i] != other[i])
        a = sum((1-t[i]) << (b-i-1) for i in range(j))
        assert truth[t, 1 << j, a, subset[j]]
        assert not truth[other, 1 << j, a, superset[j]]
        anchors += 1
        for (p, q), (z, zz), (u, v) in product(pairs(length), pairs(length), pairs(words)):
            tests += 1
            if truth[t, p, z, u] and not truth[other, q, zz, v]:
                drops += 1
                assert p == q == 1 << j
                assert sub(subset[j], u) and sub(v, superset[j])
                assert z >> (b-j) == zz >> (b-j) == a >> (b-j)
    print("anchor pairs", anchors, "ordered comparisons", tests, "row drops", drops)

def errors():
    # For each prefix predictor, encode true symbols by prediction errors.
    for b in range(1, 4):
        for predictor in range(1 << ((1 << b)-1)):
            records = set()
            for t in product((0, 1), repeat=b):
                node = 1
                record = 0
                for bit in t:
                    pred = predictor >> (node-1) & 1
                    node = node*2 + bit
                    record = record*2 + (pred ^ bit)
                records.add(record)
            assert len(records) == 1 << b
    print("prefix prediction trees", sum(1 << ((1 << b)-1) for b in range(1, 4)))
    b = 4
    def close(u, v):
        return (u ^ v).bit_count() <= 1
    cover = []
    for t in range(1 << b):
        if not any(close(t, u) for u in cover):
            cover.append(t)
    # Test the uniform mask and permutation exactly for radius one.
    for t in range(1 << b):
        wrong = [0]*b
        for mask, perm in product(range(1 << b), permutations(range(b))):
            s = sum((((t ^ mask) >> j) & 1) << perm[j] for j in range(b))
            u = next(v for v in cover if close(s, v))
            recovered = mask ^ sum(((u >> perm[j]) & 1) << j for j in range(b))
            for j in range(b):
                wrong[j] += (recovered ^ t) >> j & 1
        assert len(set(wrong)) == 1
        assert b*wrong[0] <= (1 << b)*factorial(b)
    print("mask trials", 4**b*factorial(b), "cover size", len(cover),
          "errors per bit", wrong[0], "out of", (1 << b)*factorial(b))

if __name__ == "__main__":
    rows()
    errors()
