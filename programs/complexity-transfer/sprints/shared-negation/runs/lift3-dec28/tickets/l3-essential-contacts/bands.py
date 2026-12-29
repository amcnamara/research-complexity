"""Finite tests of the signed-dependence clipping lemma."""
from collections import Counter
from functools import cache
from itertools import product

out = Counter()


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y-1) & x


def covers(x, n):
    return [x | (1 << j) for j in range(n) if not (x >> j & 1)]


def exhaustive():
    # A general signed function of three marked bits in complete DNF.
    for truth in range(256):
        ok = {x for x in range(8) if truth >> x & 1}
        bad = {x for x in range(8) if not ok.intersection(subsets(x))}

        @cache
        def clipped(x,a,h):
            if x.bit_count() < a:
                return False
            if x.bit_count() >= a+h:
                return True
            assert h > 0
            negative = sum(1 << j for j in range(3) if clipped(x & ~(1 << j),a,h-1))
            return any((y & x) == y and (y | negative)==7 for y in ok)

        for a,h,x in product(range(4),range(1,5),range(8)):
            b = clipped(x,a,h)
            assert not (x in ok and x.bit_count() >= a) or b
            assert not (x in bad and x.bit_count() < a+h) or not b
            for y in covers(x,3):
                assert not b or clipped(y,a,h)
                out['inclusions'] += 1
            out['codes'] += 1
            if x not in ok and a <= x.bit_count() < a+h and b:
                out['without downward premise'] += 1
    assert out['without downward premise']


def shifted():
    # Overlapping incidence sets. Direct label includes raw weight,
    # a positive threshold jump and a second bypass.
    for sets in [(3,12,48), (3,6,24), (3,5,9)]:
        n = 6
        d = max(sum(s >> i & 1 for s in sets) for i in range(n))

        def read(x):
            return sum(1 << i for i,s in enumerate(sets) if (x&s)==s)

        def remainder(x, load):
            return load*x.bit_count()-read(x).bit_count()

        def b(x):
            return 4*int(bool(x&2)) + (x&21).bit_count()

        @cache
        def clip(z,a,h):
            if z.bit_count() < a:
                return False
            if z.bit_count() >= a+h:
                return True
            # (z0 and z1) or (z2 and not z0). A witness can shrink.
            return z&3 == 3 or (bool(z&4) and clip(z&6,a,h-1))

        def raw(x,l,w):
            return any(remainder(x,d)+j >= d*l and clip(read(x),j,d*w)
                       for j in range(4))

        for x in range(1<<n):
            for y in covers(x,n):
                assert remainder(x,d) <= remainder(y,d)
                out['unit load fails'] += remainder(x,1)>remainder(y,1)
        for l,w in product(range(14),range(1,4)):
            ys = []
            for x in range(1<<n):
                z = read(x)
                q = x.bit_count()+b(x)
                good = z&3 == 3 or z&5 == 4
                bad = z&3 != 3 and z&4 == 0
                test = any(raw(x,l-i,w) for i in range(b(x)+1))
                assert not (good and q >= l) or test
                assert not (bad and q < l+w) or not test
                ys.append(test)
                out['shifted'] += 1
            for x in range(1<<n):
                assert not ys[x] or all(ys[y] for y in covers(x,n))
    assert out['unit load fails']


def wires():
    # Repeated drivers with one fixed high and one fixed low.
    m = (3,12,48)
    images = {s: 64 | sum(m[i] for i in range(3) if s >> i & 1) for s in range(8)}
    for x in range(256):
        lower = 64 | sum(g for g in m if (x&g)==g)
        upper = 64 | sum(g for g in m if x&g)
        for y in images.values():
            if (y & x)==y:
                assert y & lower == y and x & lower == lower
                out['lower sandwich'] += 1
            if (y & x)==x:
                assert x & upper == x and upper & y == upper
                out['upper sandwich'] += 1


if __name__ == '__main__':
    exhaustive()
    shifted()
    wires()
    print(dict(out))
