"""Exact face and grouping identities. Finite tests, no asymptotic parameter fit."""

from collections import Counter
from itertools import product
from math import comb

N = 6
M = 1 << N


def sign(x):
    return 1 - 2*(x.bit_count() % 2)


def weight(x):
    # Two of 32 labels can erase. The two low flag bits here use sites 4,5.
    # A toy taper equal to zero for two erasures.
    return (4, 1, 0)[(x >> 4).bit_count()]


def temporary(x):
    return (x >> 3) & 1 if x & 1 else (x >> 5)


def state(x):
    # An arbitrary many-to-one function of the full mask and temporary datum.
    return ((x & 7).bit_count() + temporary(x)) % 3


def record(x, labels):
    return (temporary(x), *(z & x & 7 for z in labels))


def square(group):
    return sum(v*v for v in group.values())


def moments():
    words = range(M)
    tested = Counter()
    face = [0]*(1+N)
    fourier = [0]*(1+N)
    for s in words:
        f = Counter()
        for x in words:
            f[state(x)] += sign(x & s)*weight(x)
        for r in range(1+N):
            fourier[r] += comb(s.bit_count(),r) * square(f)
        if not s:
            continue
        r = s.bit_count()
        for fixed in words:
            if fixed & s:
                continue
            xs = [x for x in words if x & ~s == fixed]
            v = Counter()
            for x in xs:
                v[state(x)] += sign(x & s)*weight(x)
            tested["faces"] += 1
            face[r] += square(v)*(1 << (N-r))
            for labels in product(range(8), repeat=2):
                pieces = Counter()
                values = {}
                ok = True
                for x in xs:
                    if not weight(x):
                        continue
                    h = record(x,labels)
                    pieces[h] += sign(x&s)*weight(x)
                    if values.setdefault(h,x & 7) != (x & 7):
                        ok = False
                        break
                if ok:
                    assert square(v) <= (1 << r)*square(pieces)
                    tested["grouped"] += 1
                else:
                    tested["skipped"] += 1
    assert face[1:] == fourier[1:]
    print("moments in common units", face[1:])
    print(tested)


def partitions(a):
    # Counts by number of blocks. Verify the chosen-representative bound.
    s = [1]
    checked = 0
    for n in range(1, a+1):
        s = [0] + [s[j-1] + (j*s[j] if j < len(s) else 0) for j in range(1,n+1)]
        for j in range(1, n+1):
            assert s[j] <= comb(n,j)*j**(n-j)
            checked += 1
    return checked


if __name__ == "__main__":
    moments()
    print("partition bounds", partitions(60))
