"""Exact small counts, named pair histograms, and a separating triple.

Every position is labelled. Bits encode signs with 1 standing for minus.
The sampled alternative squares test equality, not hardness.
"""

from collections import defaultdict
from itertools import product
from random import Random


def frames(h, k):
    columns = range(1 << h)
    return {a for a in product(columns, repeat=k)
            if all(2 * (x ^ y).bit_count() == h
                   for i, x in enumerate(a) for y in a[:i])}


def merge(a, b, c, d, height):
    mask = (1 << height) - 1
    return tuple(x | (y << height) for x, y in zip(a, c)) + tuple(
        x | ((mask ^ y) << height) for x, y in zip(b, d))


def cross_check():
    small = frames(2, 2)
    large = frames(4, 4)
    buckets = defaultdict(list)
    for a, b in product(small, repeat=2):
        key = tuple((x ^ y).bit_count() for x in a for y in b)
        buckets[key].append((a, b))
    seen = set()
    for bucket in buckets.values():
        for (a, b), (c, d) in product(bucket, repeat=2):
            m = merge(a, b, c, d, 2)
            assert m in large and m not in seen
            seen.add(m)
    size = max(map(len, buckets.values()))
    assert len(small)**4 <= 3**8 * len(large)
    print(f"cross {len(small)=} {len(large)=} largest={size} assemblies={len(seen)}")


def lines(x, d):
    return tuple(sum((x >> (i*d+j)) & 1 for j in range(d)) for i in range(d)) + tuple(
        sum((x >> (j*d+i)) & 1 for j in range(d)) for i in range(d))


def tile(a, b, c, d):
    z = 0
    for x, y in product(range(4), repeat=2):
        i, j = x//2, y//2
        bit = ((a, b, c, d)[2*i+j] >> (2*(x % 2)+y % 2)) & 1
        z |= (bit ^ i ^ j) << (4*x+y)
    return z


def square_check():
    small = frames(4, 2)
    buckets = defaultdict(list)
    for f in small:
        buckets[tuple(lines(x, 2) for x in f)].append(f)
    balanced = [x for x in range(1 << 16) if lines(x, 4) == (2,)*8]
    large = {(x, y) for x in balanced for y in balanced if (x ^ y).bit_count() == 8}
    seen = set()
    for bucket in buckets.values():
        for blocks in product(bucket, repeat=4):
            result = tuple(tile(*q) for q in zip(*blocks))
            assert result in large and result not in seen
            seen.add(result)
    size = max(map(len, buckets.values()))
    assert len(small)**4 <= 3**(8*2*2) * len(large)
    print(f"square {len(small)=} {len(large)=} largest={size} assemblies={len(seen)}")


def parameters(b):
    r = 1 << (((b-1).bit_length()+1)//2)
    s = r*((b-2)//(2*r))
    assert s > 0 and b <= r*r < 4*b and s % r == 0
    return r, s


def walsh(a, c):
    return (a & c).bit_count() % 2


def easy(b, u, v, z):
    r, s = parameters(b)
    t, j = divmod(z, b)
    if t == 0:
        return int(u == j)
    if t == 1 or u == 0:
        return int(v == j)
    x = u - 2
    if not (0 <= x < 2*s and v < 2*s):
        return 0
    return int(x >= s) ^ int(v >= s) ^ walsh(x % r, j//r) ^ walsh(v % r, j % r)


def tables(b, rng):
    r, s = parameters(b)
    # Take an arbitrary simultaneous permutation and cell sign change on
    # a quadrant. Reuse that frame in all four quadrants.
    perm = list(range(s*s))
    rng.shuffle(perm)
    flips = [rng.randrange(2) for _ in perm]
    standard, varied = [], []
    for u, v in product(range(b), repeat=2):
        word = sum(easy(b, u, v, z) << z for z in range(3*b))
        standard.append(word)
        x = u-2
        if 0 <= x < 2*s and v < 2*s:
            i = (x % s)*s + v % s
            a, c = divmod(perm[i], s)
            flip = flips[i] ^ (x >= s) ^ (v >= s)
            w = sum((walsh(a % r, j//r) ^ walsh(c % r, j % r) ^ flip) << j
                    for j in range(b))
            word = word % (1 << (2*b)) | (w << (2*b))
        varied.append(word)
    return standard, varied


def named(rows, b, doubled):
    if doubled:
        rows = rows + [x ^ ((1 << (3*b))-1) for x in rows]
    n = len(rows)
    mask = (1 << n) - 1
    cols = [sum(((w >> z) & 1) << i for i, w in enumerate(rows)) for z in range(3*b)]
    return [z for c in cols for z in (c, c ^ mask)]


def hist(x, y, n):
    # Named tuple of 00,01,10,11 counts. No ordering of the columns is lost.
    return n-(x | y).bit_count(), (y & ~x).bit_count(), (x & ~y).bit_count(), (x & y).bit_count()


def compare(b, rng):
    easy_rows, other_rows = tables(b, rng)
    assert easy_rows != other_rows
    m = b*b
    row_mask = (1 << (3*b))-1
    for rows in (easy_rows, other_rows):
        # Exactly the conditions in the recovery test on raw coordinates.
        assert len(set(rows + [x ^ row_mask for x in rows])) == 2*m
    tests = 0
    for doubled in (False, True):
        n = m*(1+doubled)
        a, c = [named(rows, b, doubled) for rows in (easy_rows, other_rows)]
        assert len(set(a)) == len(set(c)) == 6*b
        for x, z in zip(a, c):
            for y, w in zip(a, c):
                assert hist(x, y, n) == hist(z, w, n)
                tests += 1
        if not doubled:
            # Every named U,V,W triple extracts the intended bit.
            for col, rows in ((a, easy_rows), (c, other_rows)):
                for u, v in product(range(b), repeat=2):
                    indicator = col[2*u] & col[2*(b+v)]
                    assert indicator == 1 << (u*b+v)
                    word = sum((indicator & col[2*(2*b+j)]).bit_count() << j for j in range(b))
                    assert word == rows[u*b+v] >> (2*b)
    delta = sum((x ^ y).bit_count() for x, y in zip(easy_rows, other_rows))
    r, s = parameters(b)
    print(f"b={b} r={r} side={2*s} named pairs={tests} distinguishing triples={delta}")
    return tests


if __name__ == "__main__":
    cross_check()
    square_check()
    rng = Random(20261227)
    print("total named pairs", sum(compare(b, rng) for b in (10, 16, 18, 31, 64, 65, 82)))
