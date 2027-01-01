"""Exact coordinate-basis counts. No assumptions about nonzero minors' sizes."""
from itertools import combinations_with_replacement as triples
from math import comb


def dim(u):
    return len(u).bit_length() - 1


def proj(u, subset):
    return frozenset(x & subset for x in u)


def small_spaces(n):
    masks = range(1 << n)
    full = (1 << n) - 1
    spaces = {frozenset([0])}
    for _ in range(n):
        spaces = {s.union(x ^ t for x in s) for s in spaces for t in masks}
    size = {s: sum(mask.bit_count() == dim(s) and len(proj(s, mask)) == len(s)
                   for mask in masks) for s in spaces}
    mass = {s: z << dim(s) for s, z in size.items()}
    groups = list(triples(masks, 3))
    counts = [0, 0, 0, 0]
    for s in spaces:
        short = [dim({v for v in s if not v & ~m}) for m in masks]
        reduced = [mass[proj(s, full ^ m)] for m in masks]
        for i, j, k in groups:
            r = short[i | j | k]
            val = min(reduced[i], reduced[j], reduced[k])
            assert val * 6**r <= mass[s] * 5**r
            counts[0] += 1
            if min(dim(proj(s, full ^ u)) for u in (i, j, k)) < dim(s):
                counts[1] += 1
        for u in spaces:
            if not u <= s:
                continue
            for v in spaces:
                if not v <= s or dim(u)+dim(v) != dim(s) or len(u & v) > 1:
                    continue
                support = sum(1 << i for i in range(n) if any(x >> i & 1 for x in v))
                assert size[s] <= size[u]*comb(support.bit_count(), dim(v))
                counts[2] += 1
        for m in masks:
            supported = {x for x in s if not x & m}
            orthogonal = {y for y in masks if all((x & y).bit_count() % 2 == 0 for x in s)}
            assert proj(orthogonal, full ^ m) == {y for y in masks if not y & m and
                        all((x & y).bit_count() % 2 == 0 for x in supported)}
            counts[3] += 1
    return counts


def reuse():
    # r disjoint rows on equal blocks of 3^k positions. At each step
    # three deletion choices partition the remaining support evenly.
    cases = 0
    for r in range(1, 7):
        for k in range(1, 9):
            left = 3**k
            start = (2*left)**r
            for _ in range(k):
                assert left % 3 == 0
                before = (2*left)**r
                left = 2*left//3
                assert (2*left)**r * 6**r <= before * 5**r
            assert left == 2**k
            assert (2*left)**r * 6**(k*r) <= start * 5**(k*r)
            cases += 1
    return cases


if __name__ == "__main__":
    print("three choices, including rank loss, direct sums, restriction duality",
          small_spaces(4))
    print("repeated block uses", reuse())
