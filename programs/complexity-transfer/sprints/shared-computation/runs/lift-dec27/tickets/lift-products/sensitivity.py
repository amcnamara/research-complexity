"""Enumerate Boolean functions on the even layer of a small binary cube.

The necessary local condition is that no word has two disjoint sensitive
blocks. Verify the constant or literal conclusion and its small boundary.
"""
from itertools import combinations


def check(k):
    words = [i for i in range(1 << k) if i.bit_count() % 2 == 0]
    lookup = {x: j for j, x in enumerate(words)}
    pairs = [(1 << a) | (1 << b) for a, b in combinations(range(k), 2)]
    tests = set()
    for j, z in enumerate(words):
        for a, b in combinations(pairs, 2):
            if a & b == 0:
                tests.add((1 << j, (1 << lookup[z ^ a]) | (1 << lookup[z ^ b])))

    def possible(f):
        for center, neighbors in tests:
            if f & center:
                if not f & neighbors:
                    return False
            elif f & neighbors == neighbors:
                return False
        return True

    mask = (1 << len(words))-1
    simple = {0, mask}
    for i in range(k):
        f = sum(((x >> i) & 1) << j for j, x in enumerate(words))
        simple |= {f, f ^ mask}
    survivors = {f for f in range(mask+1) if possible(f)}
    assert simple <= survivors
    if k >= 5:
        assert simple == survivors
    print("k functions condition literals-including-constants",
          k, mask+1, len(survivors), len(simple))


for width in (3, 4, 5):
    check(width)
