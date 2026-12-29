"""Exact local enumeration, rank labels, one common selector and the star paths."""
from fractions import Fraction
from itertools import product
from functools import lru_cache


@lru_cache(None)
def rank(mask):
    if not mask:
        return 0
    x = (mask & -mask).bit_length()-1
    span = {0}
    while mask:
        y = (mask & -mask).bit_length()-1
        mask &= mask-1
        span |= {r ^ x ^ y for r in span}
    return len(span).bit_length()-1


def label(d, u, z, c):
    return max(c, (u+1)*(u > 0), (d+2+z)*(u > 0)*c)


def unpack(d, s):
    if s <= 1:
        return s, 0
    if s <= d+1:
        return 0, s-1
    return 1, s-d-2


def rows(a, h):
    return tuple((a >> 2*i) & 3 for i in range(h))


def data(a, b):
    h = len(a)
    left, right = (int(any(x & 1 for x in r)) + 2*int(any(x & 2 for x in r))
                   for r in (a, b))
    opp = (int(bool(left & 1 and right & 2)), int(bool(left & 2 and right & 1)))
    c = max(opp)
    aa, bb = (tuple(x*c for x in r) for r in (a, b))
    relaxed = sum(1 << (h*i+j) for i, x in enumerate(a) for j, y in enumerate(b) if x and y)
    gated = sum(1 << (h*i+j) for i, x in enumerate(aa) for j, y in enumerate(bb) if x & y)
    return opp, aa, bb, relaxed, gated


def local():
    # Two free boundary bits per endpoint. Optionally pad the fourth incidence.
    n = 0
    array = [rows(a, 4) for a in range(256)]
    labels = []
    for a, b in product(array, repeat=2):
        opp, _, _, x, y = data(a, b)
        true = sum(1 << (4*i+j) for i, j in product(range(4), repeat=2)
                   if any(a[i] & k and b[j] & k for k in (1, 2)))
        s = label(4, rank(x), rank(y), max(opp))
        c, r = unpack(4, s)
        assert c == max(opp) and r == rank(true)
        assert (y if c else x) == true
        labels.append(s)
        n += 1
    assert all(v <= labels[i | (1 << j)] for i, v in enumerate(labels) for j in range(16))
    print('two-endpoint list and rank decisions', n)
    # Four incidences at each endpoint. The center's other bits need not be zero.
    for index in range(8):
        def view(p, q):
            return data(rows(p << (2*index), 8), (q,)*8)
        assert view(1, 1) == view(2, 2)
        assert view(1, 0) == view(2, 0)
        assert all(max(view(p, 3-p)[0]) == 1 for p in (1, 2))


def select(t, length):
    depth = (length-1).bit_length()
    flags = [1]
    path = 0
    gates = 0
    for i in range(depth):
        u = len(flags)
        split = [int(t >= ((2*j+1) << (depth-i-1))) for j in range(u)]
        bit = int(any(a & b for a, b in zip(flags, split)))
        gates += u+(u-1)+1+2*u
        flags = [f & x for f in flags for x in (1-bit, bit)]
        path = 2*path+bit
    assert sum(flags) == 1 and path == t and flags[t]
    assert gates == 4*(len(flags)-1)
    return flags


def decoder():
    d = (2, 4)
    maxima = (2,) + tuple(2*j+2 for j in d)
    length = 1+sum(maxima)
    table = [select(t, length) for t in range(length)]
    n = 0
    for rem, s, t in product(range(21), range(maxima[1]+1), range(maxima[2]+1)):
        parts = (rem//7, s, t)
        total = sum(parts)
        flags = table[total]
        read = []
        for i, upper in enumerate(maxima):
            other = sum(x for j, x in enumerate(parts) if j != i)
            found = [z for z in range(upper+1) if parts[i] >= z
                     and any(f and other >= v-z for v, f in enumerate(flags))]
            assert found == [parts[i]]
            read.append(found[0])
        start = 7*read[0]+sum(unpack(j, z)[1] for j, z in zip(d, read[1:]))
        actual = rem+sum(unpack(j, z)[1] for j, z in zip(d, parts[1:]))
        assert start <= actual <= start+6
        n += 1
    print('simultaneous decodes and starts', n)


def paths():
    # O is open. A and B are coherent. E is blank. X is crossed.
    n = 0
    for stars in product('OABEX', repeat=6):
        v = sum(x in 'OX' for x in stars)
        for i, a in enumerate(stars):
            if a != 'O' or 'X' in stars or 'E' in stars:
                continue
            for test in 'ABEX':
                y = stars[:i]+(test,)+stars[i+1:]
                value = sum(x in 'OX' for x in y)
                assert value == v-(test != 'X')
                assert all(x not in 'EX' for x in y) == (test in 'AB')
                n += 1
    print('open-site transitions', n)
    delta = Fraction(1, 131072)-Fraction(1, 134400)
    n = 0
    for e, b, shift in product(range(24, 153), (5, 64, 10**9), (-1, 0, 1)):
        p = 16*(2**e+shift)
        D = p//19200-1
        m = min((p//16-17*D)//b, int(delta*p/(16*b+4)))
        L = 1+D//7+(8*b+2)*m
        assert (L-1).bit_length() <= (p-1).bit_length()-17
        n += 1
    print('capacity cases', n)


if __name__ == '__main__':
    local()
    decoder()
    paths()
