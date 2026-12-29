"""A three-step transition witness with perfectly distinguishing labels."""
from itertools import product

# Bit zero is the first equation. The third equation is zero.
real = (0, 1, 2)
extra = (1, 2)
names = (0, 1, 2, 3)
cases = list(product(extra, names))


def rhs(u, positions, e):
    return (1 if u & 2 and positions > 1 else 0) ^ (2 if u & 4 and positions > 2 else 0) ^ (e if u & 8 else 0)


def expected(i, e, t):
    return {x + 8*z for x in range(1 << i) for z in range(2)
            if (rhs(x + 8*z, i, e) ^ t) % (1 << i) == 0}


for allow_change in (False, True):
    old = {(e, t): {0, 8} for e, t in cases}
    for i, column in enumerate(real, start=1):
        new = {(e, t): set() for e, t in cases}
        for e, t in cases:
            for k, bit, z in product(extra, (0, 1), (0, 1)):
                if not allow_change and e != k:
                    continue
                # Identity labels make the convolution exact.
                sums = old[k, t]
                for a, active in ((column, bit), (e, z)):
                    if active:
                        sums = {x ^ y for x in sums for y in old[k, a]}
                for x in sums:
                    if x & 8:
                        continue
                    out = x + (bit << (i-1)) + 8*z
                    if ((rhs(out, i, e) ^ t) >> (i-1)) & 1 == 0:
                        new[e, t].add(out)
            assert new[e, t] <= expected(i, e, t)
            if allow_change:
                assert new[e, t] == expected(i, e, t)
        if not allow_change and i == 1:
            assert not new[2, 3] and new[1, 3]
        if not allow_change and i == 2:
            assert not new[1, 3] and not new[2, 3]
        old = new
    found = [{x for x in old[k, 3] if not x & 8} for k in extra]
    assert found == ([{6, 7}, {6, 7}] if allow_change else [set(), set()])
    print("change allowed", allow_change, "terminal real vectors", found)
