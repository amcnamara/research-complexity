"""Finite checks for the witness conventions, independent of a decoding strategy."""
from itertools import combinations
from math import comb


def patterns(n):
    words = range(2**n)
    triples = list(combinations(words, 3))
    # Verify exactly the mutual edges of the locality-one example.
    for r in triples:
        a, b, c = [2**n + x for x in r]
        j = (a ^ b) & -(a ^ b)
        if a & j:
            a, b = b, a

        def successor(x):
            return b if x >> n else a

        def predecessor(x):
            return c if x & j else 0

        assert predecessor(0) == 0
        actual = {(x, successor(x)) for x in range(2**(n+1))
                  if predecessor(successor(x)) == x}
        assert actual == {(0, a), (c, b)}
    print("Width and checked triples:", n, len(triples))


def common():
    universe = range(8)
    checked = 0
    for block in combinations(universe, 5):
        family = list(combinations(block, 3))
        assert all(set(s) & set(t) for s, t in combinations(family, 2))
        assert not set.intersection(*(set(s) for s in family))
        for mask in range(256):
            side = {x for x in universe if mask >> x & 1}
            majority = int(len(side.intersection(block)) >= 3)
            possible = set.intersection(*({int(x in side) for x in t}
                                          for t in family))
            assert possible == {majority}
            hits = all(side.intersection(t) for t in family)
            assert hits == bool(majority)
            checked += 1
    # One list of size three can hit many different five-name families.
    for size in range(9):
        candidates = set(range(size))
        copies = sum(len(candidates.intersection(block)) >= 3
                     for block in combinations(universe, 5))
        assert copies == sum(comb(size, j)*comb(8-size, 5-j) for j in range(3, 6))
    print("Five-name families times Boolean questions:", checked)


def arithmetic():
    for n in range(2, 1025):
        N, L = 2**n, n*n
        if n <= 4:
            assert L >= N-2
            continue
        assert N >= L+3
        depth = n-(L.bit_length()-1)
        assert L*2**(depth-1) < N <= L*2**depth
        if n in (5, 16, 64, 128, 1024):
            print("Width, tests, persistent cost, adaptive lower bound:",
                  n, L, depth, 3*depth-2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    for width in range(2, 6):
        patterns(width)
    common()
    arithmetic()
