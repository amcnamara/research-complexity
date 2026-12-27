"""Finite sanity checks for prices.md and the affine obstruction in scale.md.
No numerical optimization is used as evidence of the general upper bounds.
"""
from collections import Counter
from math import sqrt


def local(word, mask, length):
    """The positions with a 1 in mask are visible."""
    label = 0
    for j in range(length):
        u, v = 1 << j, 1 << (length + j)
        if mask & u and mask & v:
            if bool(word & u) != bool(word & v):
                return None
        elif mask & (u | v):
            label = 2 * label + int(bool(word & mask & (u | v)))
    return label


def equality_cases():
    count = Counter()
    cases = set()
    for h in range(6):
        half = (1 << h) - 1
        full = (1 << (2*h)) - 1
        for mask in range(full+1):
            count["splits"] += 1
            left = mask & half
            right = mask >> h
            d = 1 << (left ^ right).bit_count()
            fail_a = bool(left & right)
            fail_b = (left | right) != half
            cases.add((d, int(fail_a) + int(fail_b)))
            labels = set(range(d))
            pairs = set()
            for word in range(full+1):
                a = local(word & mask, mask, h)
                b = local(word & (mask ^ full), mask ^ full, h)
                real = (word & half) == (word >> h)
                gram = int(a is not None and a == b)
                assert gram == real and 1 - gram == (not real)
                pairs.add((a, b))
                count["word/split pairs"] += 1
            # Every core cell and every asserted local failure cell occurs.
            rows = labels | ({None} if fail_a else set())
            cols = labels | ({None} if fail_b else set())
            assert pairs == {(a, b) for a in rows for b in cols}
    return count, cases


def optima(d, failures):
    b = 1 / d
    a = 1 - b
    if failures == 0:
        return
    if failures == 1:
        def f(x):
            return a*sqrt(x) + sqrt(1-(1-a*a)*x)
        x0 = min(1., a*a/(1-a*a))
        value = 1/sqrt(1-a*a) if a*a <= .5 else 2*a
    else:
        def f(x):
            # Core contrasts plus sum of absolute eigenvalues of 2x2 block.
            disc = (a*x - (1-x))**2 + 4*x*(1-x)
            return a*x + sqrt(disc)
        h = 4*b-b*b
        x0 = min(1., (b+2*a*sqrt(b/(a*a+h)))/h)
        value = (a+2*sqrt(d+2))/(4-b) if d < 8 else 2*a
    assert 0 <= x0 <= 1 and value <= 2
    assert abs(f(x0) - value) < 1e-12
    assert max(f(i / 4096) for i in range(4097)) <= value + 1e-12


def sparse():
    for r in range(7):
        d = 1 << r
        h = [[(-1)**((i & j).bit_count() % 2) for j in range(d)]
             for i in range(d)]
        for i, u in enumerate(h):
            for j, v in enumerate(h):
                assert sum(x*y for x, y in zip(u, v)) == d*(i == j)
        for sign in (1, -1):
            size = sum(x == sign for row in h for x in row)
            assert 2*size == d*d + sign*d
            # Uniform-weight nuclear dual pairing with sign*H/sqrt(d).
            assert abs(size/(d*sqrt(d)) - (sqrt(d)+sign/sqrt(d))/2) < 1e-12
            assert size/(d*sqrt(d)) <= size**.25 + 1e-12


def cosets():
    space = {0}
    for g in (0b1010101, 0b0110011, 0b0001111):
        space |= {x ^ g for x in space}
    shift = 0b1110000
    support = {x ^ shift for x in space}
    label = [min(x ^ y for y in space) for x in range(128)]
    assert len(space) == 8 and shift not in space
    for mask in range(128):
        for word in range(128):
            u = word & mask
            v = word ^ u
            assert (label[u] == label[shift ^ v]) == (word in support)


if __name__ == "__main__":
    count, cases = equality_cases()
    for d, failures in sorted(cases):
        optima(d, failures)
    sparse()
    cosets()
    print(dict(count), sorted(cases))
    print("Character squares through 64 and 128 affine splits checked")
