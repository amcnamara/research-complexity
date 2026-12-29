"""Synthetic ordered name pools. Positions are numbered within the printed field."""
from itertools import combinations, product
from math import comb


def radius(ell, h):
    r, volume = 0, 0
    for j in range(ell):
        volume += comb(ell-1, j)
        if volume >= 1 << h:
            break
        r = j+1
    return r


def xors(words, bound):
    result = set()
    for j in range(bound+1):
        for subset in combinations(words, j):
            total = 0
            for v in subset:
                total ^= v
            result.add(total)
    return result


def make_pool(b, d):
    ell, h = b*d, b//2
    assert d >= 2 and ell-h >= b+2
    r = radius(ell, h)
    cols = [1 << i for i in reversed(range(h))]
    while len(cols) < ell:
        excluded = xors(cols, r-1)
        assert len(excluded) < 1 << h
        cols.append(next(i for i in range(1, 1 << h) if i not in excluded))
    return r, tuple(cols)


def label(b, cols, slot, index):
    n = 1 << b
    value = 0
    for col in cols:
        value = (value << 1) | ((index & col).bit_count() & 1)
    return value ^ (n+slot)


def check(b, d):
    r, cols = make_pool(b, d)
    ell, h = len(cols), b//2
    n, m = 1 << b, 1 << ell
    assert r >= h//(16*d)
    pools = [[label(b, cols, j, x) for x in range(1 << h)] for j in (1, 2, 3)]
    assert [group[0] for group in pools] == [n+1, n+2, n+3]
    assert len(set().union(*pools)) == 3*(1 << h)
    for group in pools:
        for x, v in enumerate(group):
            assert n < v < m and (v >> (ell-h)) == x
    # All projections of cardinality r on the underlying linear code have full rank.
    for sel in combinations(range(ell), r):
        assert len(xors([cols[i] for i in sel], r)) == 1 << r
        if h <= 6:
            for group in pools:
                counts = [0]*(1 << r)
                for v in group:
                    bits = sum(((v >> j) & 1) << i for i, j in enumerate(sel))
                    counts[bits] += 1
                assert set(counts) == {1 << (h-r)}
    # A low output bit together with its defining prefix parity is constant
    # in the first pool. The same parity need not be constant on legal names.
    mask = 1 | (cols[-1] << (ell-h))
    sign = ((n+1) & mask).bit_count() & 1
    assert all((v & mask).bit_count() % 2 == sign for v in pools[0])
    assert any((v & mask).bit_count() % 2 != sign for v in (n+2, n+3))
    assert mask.bit_count() > r
    print("b,d,h,r,pool size,exposing parity weight", b, d, h, r,
          1 << h, mask.bit_count())


def expansion():
    # A disjunction of equality atoms becomes a conjunction over bit choices.
    ell = 3
    triples = list(product(range(1 << ell), repeat=3))
    count = 0
    for a in triples:
        for b in triples:
            # Any of three possible contacts, not necessarily distinct.
            direct = any(a[i] == b[i] for i in range(3))
            expanded = all(any(((a[i] ^ b[i]) >> bits[i]) & 1 == 0
                               for i in range(3)) for bits in product(range(ell), repeat=3))
            assert direct == expanded
            count += 1
    print("three positive equality literals, checks", count)


if __name__ == "__main__":
    for pair in ((4, 2), (8, 3), (12, 2), (16, 2), (22, 2)):
        check(*pair)
    expansion()
