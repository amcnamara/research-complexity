"""Finite controls. Run with assertions enabled and no extra dependencies."""

from collections import Counter
from itertools import combinations, product
from math import comb


def difference_flats(b):
    # Translate three words by the first. Every codimension <= b+1 affine
    # set has an image of dimension >= b-1 on the remaining two differences.
    size = 1 << b
    collisions = [{i | (j << b) for i in range(size) for j in range(size)
                   if test(i, j)}
                  for test in (lambda i, j: i == 0, lambda i, j: j == 0,
                               lambda i, j: i == j)]
    bad = set.union(*collisions)
    flats = {frozenset([x]) for x in bad}
    for _ in range(b - 1):
        larger = set()
        for flat in flats:
            a = min(flat)
            for x in bad - flat:
                other = {z ^ x ^ a for z in flat}
                if other <= bad:
                    larger.add(flat | other)
        flats = larger
    exceptional = sum(not any(flat <= edge for edge in collisions) for flat in flats)
    return len(flats), exceptional


def four_leaves():
    # One depth-five tree on four 4-bit words. The second comparison can
    # route a point to an entirely different equality when the root agrees.
    counts = Counter()
    for a, b, c, d in product(range(16), repeat=4):
        if (a ^ b) & 1:
            left = not (a ^ c) & 1
            chosen = a if left else b
            assert not (chosen ^ c) & 1
            pair = "ac" if left else "bc"
            hit = (chosen ^ c) >> 1 == 0
        elif (c ^ d) & 1:
            pair = "ab"
            hit = (a ^ b) >> 1 == 0
        else:
            pair = "cd"
            hit = (c ^ d) >> 1 == 0
        if hit:
            counts[pair] += 1
            assert dict(ab=a == b, bc=b == c, ac=a == c, cd=c == d)[pair]
    assert counts == dict.fromkeys(("ab", "ac", "bc", "cd"), 16**3 // 2)
    return sorted(counts.items())


def flags(A, B, C, z):
    b = len(A)
    flags = []
    for i, j in product(range(b), repeat=2):
        a, v, r = A[i], B[j], (i + j) % b
        bit = 1 << r
        rest = (1 << b) - 1 - bit
        if (a ^ v) & bit:
            picked = v if (a ^ z) & bit else a
            flags.append(((picked ^ z) & rest) == 0)
        else:
            flags.append(((a ^ v) & rest) == 0)
        for x, y, other in [(v, C[i], a), (a, C[j], v)]:
            flags.append(other == z if (x ^ y) & bit else ((x ^ y) & rest) == 0)
    return flags


def detector():
    # Only between-block pairs and the two omitted sets are part of this test.
    quiet = 0
    for words in product(range(4), repeat=7):
        A, B, C, z = words[:2], words[2:4], words[4:6], words[6]
        expected = (any(set(S) & set(T) for S, T in combinations([A, B, C], 2))
                    or z in A or z in B)
        assert any(flags(A, B, C, z)) == expected
        quiet += not expected
    assert quiet > 0
    # b=4 allows one collision among otherwise distinct words.
    witness = list(range(13))
    assert not any(flags(witness[:4], witness[4:8], witness[8:12], witness[-1]))
    for i in range(8):
        assert any(flags(witness[:4], witness[4:8], witness[8:12], witness[i]))
    return 4**7, quiet


def pack(start, n):
    if n < 3:
        return
    k = n // 3
    for i, j in product(range(k), repeat=2):
        yield start + i, start + k + j, start + 2*k + (i+j) % k
    for a in range(3):
        yield from pack(start + a*k, k)


def packing():
    for n in range(3, 97):
        used = [set() for _ in range(n)]
        edges = set()
        for triple in pack(0, n):
            hub = next(i for i in range(2*n) if all(i not in used[a] for a in triple))
            for a in triple:
                used[a].add(hub)
            for edge in combinations(triple, 2):
                assert edge not in edges
                edges.add(edge)
        assert sum(map(len, used)) == len(edges)
        assert comb(n, 2) - len(edges) <= 2*n*n.bit_length()


def parameters():
    total = 0
    for w in range(64, 257):
        b, m, size, q = 2*w, 1 << w, 6*w**5, 6*w
        assert 16*size < m
        assert (16*108*w**6)**4 < m**3
        for h in range(1, w//2 + 1):
            d = b + h
            assert 2*d*w**4 <= size and 2*h+1 <= d
            assert 2*(q*size+2*q*q)*m + 2*size*(1 << (b-d//2)) < m*(1 << (b-d//2))
            total += 1
    return total


if __name__ == "__main__":
    small, large = difference_flats(2), difference_flats(4)
    assert small[1] and large[1] == 0
    print("affine sets and exceptions", small, large)
    print("four-leaf counts", four_leaves())
    print("selector assignments and quiet cases", detector())
    packing()
    print("94 packings checked, parameter pairs", parameters())
