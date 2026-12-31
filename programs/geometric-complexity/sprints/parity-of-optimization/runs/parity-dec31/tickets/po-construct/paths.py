"""Finite checks of mixed-residue identities, path counts and adverse cases."""
from collections import Counter
from itertools import product
from math import comb, isqrt, prod
from operator import xor
from functools import reduce


def outer(a, b, m):
    return sum(b << (m*i) for i in range(m) if (a >> i) & 1)


def total(seq):
    return reduce(xor, seq, 0)


def bases(m, k):
    if k == 0:
        yield ()
        return
    for prev in bases(m, k-1):
        span = {total(u for i, u in enumerate(prev) if mask >> i & 1)
                for mask in range(1 << len(prev))}
        assert len(span) == 1 << (k-1)
        for u in range(1 << m):
            if u not in span:
                yield prev + (u,)


def test_factors(m, k):
    """All independent increment pairs at fixed initial row and final column."""
    inc = list(bases(m, k))
    assert len(inc) == prod(2**m - 2**i for i in range(k))
    exact = Counter()
    residue = Counter()
    seen_x = set()
    start, end = (1 << m)-1, 1
    # Erase the line spanned by the all-ones matrix.
    mask = (1 << (m*m))-1
    for u, v in product(inc, repeat=2):
        a = [start ^ total(u[:i]) for i in range(k+1)]
        b = [end ^ total(v[i:]) for i in range(k+1)]
        t = total(outer(a[i], b[i], m) for i in range(k+1))
        t ^= total(outer(a[i+1], b[i], m) for i in range(k))
        t ^= outer(start, end, m)
        assert t == total(outer(u[i], b[i] ^ end, m) for i in range(k))
        assert (t, u) not in seen_x
        seen_x.add((t, u))
        exact[t] += 1
        residue[min(t, t ^ mask)] += 1
    assert max(exact.values()) == prod(2**k - 2**i for i in range(k))
    assert max(residue.values()) <= 2**(k*k+1)
    return len(seen_x)


def cycle():
    # Seven nonzero 3-bit labels on each side. Two independent paths
    # can have identical endpoints and telescoped matrix.
    w = (1, 2, 4, 3, 6, 7, 5)
    l, r = {1: 0}, {}
    for i, a in enumerate(w):
        c = w[(i+1) % 7]
        r[a] = l[a] ^ outer(a, a, 3)
        v = r[a] ^ outer(c, a, 3)
        assert c not in l or l[c] == v
        l[c] = v
    assert len(l) == len(r) == 7
    inc = set(bases(3, 3))
    paths = [(w[:4], w[:4]), ((1, 5, 7, 6), (5, 7, 6, 3))]
    for a, b in paths:
        for z in (a, b):
            assert tuple(i ^ j for i, j in zip(z, z[1:])) in inc
        tx = total(outer(a[i] ^ a[i+1], b[i] ^ b[3], 3) for i in range(3))
        assert tx == outer(1, 3, 3) ^ l[1] ^ r[3]


def rectangles(m):
    # The quotient forgives one common d-by-d block, with d varied.
    # For each prefix class pair, compare each cell to two baseline edges.
    labels = range(1 << m)
    for d in range(m+1):
        suffix = (1 << d) - 1
        mask = outer(suffix, suffix, m)
        for a, b in product(labels, repeat=2):
            u, v = a & ~suffix, b & ~suffix
            diff = outer(a, b, m) ^ outer(u, b, m) ^ outer(a, v, m) ^ outer(u, v, m)
            assert diff == outer(a ^ u, b ^ v, m)
            assert not diff & ~mask
            if a != u and b != v:
                assert diff


def center(m):
    # Weight k counts nonanchor bits. The proposed word has weight m.
    # Check the two scores by cardinalities and every feasible overlap.
    value = m*m
    assert 2*m*(2*m-1) > value
    for k in range(2*m+1):
        free = k*(2*m-1) - 2*comb(k, 2)
        taken = free + value - 2*m*k
        assert free == value - (k-m)**2 and taken == value - k*k
        for overlap in range(max(0, k-m), min(k, m)+1):
            # Three times the base price plus the prescribed perturbation.
            f = 3*free + 2*overlap - k
            t = 3*taken + m + 2*overlap - k
            tied = 3*value + m
            assert f <= tied and (f == tied) == (k == overlap == m)
            assert t <= tied and (t == tied) == (k == 0)
    assert comb(m, m//2)*(m+1) >= 2**m


def numeric(m):
    for r in range(m*m+1):
        k = isqrt(2*m+r-1)+1
        assert k*k >= 2*m+r
        assert k*(2*k+1) > 2*m+r+k*k


if __name__ == "__main__":
    cases = sum(test_factors(m, k) for m in range(1, 4) for k in range(1, m+1))
    print("independent factor pairs:", cases)
    cycle()
    print("two distinct length-seven paths with the same endpoints checked")
    for size in range(1, 7):
        rectangles(size)
    for size in range(1, 65):
        center(size)
        numeric(size)
    print("block quotients through m=6, center scores and exponents through m=64 checked")
