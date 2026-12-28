"""Finite controls for the shared missing completion in separation.md."""
from itertools import combinations, product
from math import comb


def sets(n, k):
    return tuple(frozenset(s) for s in combinations(range(n), k))


def extensions():
    n, d = 8, 2
    left = sets(n, d)
    pairs = sets(4, 2)
    cols = [(s, b) for s in pairs for b in left]
    suppliers = tuple(product(range(4), left))
    checks = 0
    for s, b in cols:
        admitted = [(i, a) for i, a in suppliers if i in s and not a & b]
        for i, a in suppliers:
            if i in s and not a & b:
                continue
            witness = min(a if i not in s else a & b)
            assert all(j != i or witness not in c for j, c in admitted)
            checks += 1
    return checks


def orientations():
    n = 6
    pairs = sets(n, 2)
    blocks = 0
    for mask in range(1, 1 << len(pairs)):
        block = [e for i, e in enumerate(pairs) if mask >> i & 1]
        if not all(a & b for a, b in combinations(block, 2)):
            continue
        common = set.intersection(set(range(n)), *block)
        if common:
            center = min(common)
            endpoints = [next(iter(e-{center})) for e in block]
            assert len(set(endpoints)) == len(block)
        else:
            assert len(block) == len(set.union(set(), *block)) == 3
            assert any(len(set(p)) == 3 for p in product(*block))
        blocks += 1
    return blocks


def restrictions():
    # Two ordinary rectangle separators for each of two groups.
    # Fix ordered singleton anchors. For 6 remaining symbols
    # the collision case is guaranteed if at most 2 separators survive.
    n = 8
    masks = range(1 << n)
    checks = 0
    for x, y in combinations(masks, 2):
        separators = [x, y, x ^ y, x & y]
        a0, b0 = 1, 2  # fixed by symmetry
        survive = [t for t in separators if t & a0 and not t & b0]
        if len(survive) > 2:
            continue
        patterns = {}
        for i in range(2, n):
            k = tuple(bool(t & (1 << i)) for t in survive)
            if k in patterns:
                a = a0 | (1 << patterns[k])
                b = b0 | (1 << i)
                assert not a & b
                for group in (separators[:2], separators[2:]):
                    assert all(a & ~t or b & t for t in group)
                checks += 1
                break
            patterns[k] = i
        else:
            raise AssertionError("no common collision")
    return checks


def averaging():
    checks = 0
    for d in range(2, 9):
        n = 4**d
        for s in (d-1, d):
            den = comb(n, s)*comb(n-s, s)
            for size in range(n+1):
                assert comb(size, s)*comb(n-size, s)*4**s <= 2*den
                checks += 1
    return checks


if __name__ == "__main__":
    print("blocked extensions, intersecting blocks", extensions(), orientations())
    print("simultaneous completions, size bounds", restrictions(), averaging())
