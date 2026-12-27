"""Finite extensional tests for positive constraints, unions, and the two tags."""

from functools import reduce
from itertools import product
from operator import and_, or_

from checks import tables, value, words


def le(x, y):
    return not x & ~y


def high(r, x):
    return 2*x.bit_count() >= r


def ordered(r):
    return ((a, b) for a, b in product(tables(r), repeat=2) if le(a, b))


def switch(r, a, b):
    return tuple(value(a if high(r, x) else b, x) for x in words(r))


def increasing(domain, g):
    return all(not (le(x, y) and g[x] > g[y]) for x in domain for y in domain)


def covers(r):
    return [(x, x | (1 << i)) for x in words(r) for i in range(r) if not x >> i & 1]


def constraints():
    maps = domains = good = 0
    for r in range(1, 4):
        w = words(r)
        fixed = []
        for functions in product(tables(r), repeat=r):
            m = [sum(value(f, x) << i for i, f in enumerate(functions)) for x in w]
            lo, hi = [], []
            for x in w:
                l = u = x
                for _ in range(r):
                    l &= m[l]
                    u |= m[u]
                assert le(l, m[l]) and le(m[u], u)
                assert all(le(y, l) for y in w if le(y, x) and le(y, m[y]))
                assert all(le(u, y) for y in w if le(x, y) and le(m[y], y))
                lo.append(l)
                hi.append(u)
            assert all(le(lo[x], lo[y]) and le(hi[x], hi[y]) for x, y in covers(r))
            fixed.append((lo, hi))
            maps += 1
        if r > 2:
            continue
        for (lo, _), (_, hi) in product(fixed, repeat=2):
            repair = [hi[x] if high(r, x) else lo[x] for x in w]
            assert all(le(repair[x], repair[y]) for x, y in covers(r))
            domain = {x for x in w if repair[x] == x}
            assert set(repair) == domain
            assert all(high(r, repair[x]) == high(r, x) for x in w)
            for a, b in ordered(r):
                j = switch(r, a, b)
                ok = increasing(domain, j)
                assert ok == increasing(w, [j[z] for z in repair])
                good += ok
                domains += 1
    print("positive lists", maps, "constraint/branch tuples", domains, "admissible", good)


def hulls(r, code):
    lo, hi = {0}, {(1 << r)-1}
    for x in code:
        if high(r, x):
            hi |= {w & x for w in hi if high(r, w & x)}
        else:
            lo |= {w | x for w in lo if not high(r, w | x)}
    return lo, hi


def side_fix(r, code, x):
    if high(r, x):
        return reduce(and_, (z for z in code if le(x, z)), (1 << r)-1)
    return reduce(or_, (z for z in code if le(z, x)), 0)


def triple(r, x):
    return x | (x << r) | (x << (2*r))


def pack(r, x, a, b):
    constants = 0 if r % 2 else 3 << (3*r+2)
    return triple(r, x) | (a << (3*r)) | (b << (3*r+1)) | constants


def decode(r, big, y):
    mask = (1 << r)-1
    if high(big, y):
        return (y | (y >> r) | (y >> (2*r))) & mask
    if not r % 2 and y >> (3*r+2) != 3:
        return 0
    return (y & (y >> r) & (y >> (2*r))) & mask


def answer(r, big, y):
    tags = (y >> (3*r)) & 3
    return bool((tags & 1) if high(big, y) else tags)


def augmented():
    raw = codes = fails = pairs = altered = 0
    for r in range(1, 4):
        big = 3*r + 2 + (2 if not r % 2 else 0)
        w = words(r)
        full = words(big)
        decoder = [decode(r, big, y) for y in full]
        assert all(high(r, decoder[y]) == high(big, y) for y in full)
        assert all(le(decoder[x], decoder[y]) for x, y in covers(big))
        raw += len(full)
        for z, a, b in product(w, range(2), range(2)):
            assert decoder[pack(r, z, a, b)] == z
        switches = [(a, b, switch(r, a, b)) for a, b in ordered(r)]
        total = [(l, u, k) for l, u, k in switches if increasing(w, k)]
        for a, b, j in switches:
            embed = [pack(r, z, value(a, z), value(b, z)) for z in w]
            assert all(answer(r, big, embed[z]) == j[z] for z in w)
            # Every subset as a possible promise, including nonsystematic ones.
            for code_bits in words(1 << r):
                code = [z for z in w if value(code_bits, z)]
                if not increasing(code, j):
                    continue
                lo, hi = hulls(r, code)
                repair = [side_fix(r, code, z) for z in w]
                assert set(repair) == lo | hi
                ok = increasing(lo | hi, j)
                assert ok == increasing(w, [j[z] for z in repair])
                fails += not ok
                low, top = hulls(big, [embed[z] for z in code])
                assert all(not le(x, y) for x in low if answer(r, big, x)
                           for y in top if not answer(r, big, y))
                codes += 1
            # All total completions. Check on the largest possible agreement
            # set. Every independent word first decodes to one of the z below.
            for l, u, k in total:
                new = []
                for z in w:
                    aa, bb = value(a, z), value(b, z)
                    cl = aa | (bb & value(l, z))
                    cu = aa | (bb & value(u, z))
                    x = pack(r, z, aa | (high(r, z) & cl), cu | (high(r, z) & bb))
                    new.append(x)
                    assert high(big, x) == high(r, z)
                    assert answer(r, big, x) == (aa | (bb & k[z]))
                    if k[z] == j[z]:
                        assert x == embed[z]
                        altered += (aa, bb) != (value(l, z), value(u, z))
                assert all(le(new[x], new[y]) for x, y in covers(r))
                assert increasing(w, [answer(r, big, y) for y in new])
                pairs += 1
    print("independent words", raw, "increasing promises", codes, "old hull failures", fails,
          "pairs of switches", pairs, "unused branch changes on agreement points", altered)


def examples():
    code = [x | (int(bool(x & 3) or (x & 12) == 12) << 4) for x in words(4)]
    low_images = [z for z in code if not high(6, z)]
    assert 16 not in code and (17 & 18) == 16 and {17, 18} <= set(low_images)
    assert 28 in code and high(6, 28)
    j = [bool(z & 3) or (not high(6, z) and bool(z & 16)) for z in words(6)]
    domain = [z for z in words(6) if high(6, z) or not z & 16 or z & 3]
    assert set(code) <= set(domain) and increasing(domain, j)
    assert not increasing(set(domain) | {16}, j) and j[16] and not j[28]
    code = [0, 1, 2, 7]
    lo, hi = hulls(5, code)
    j = [not high(5, z) and (z & 3) == 3 for z in words(5)]
    assert increasing(code, j) and not increasing(lo | hi, j)
    print("two explicit controls passed")


if __name__ == "__main__":
    constraints()
    augmented()
    examples()
