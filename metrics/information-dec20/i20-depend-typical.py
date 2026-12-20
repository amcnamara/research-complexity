"""Exact checks for balanced translated channels with a common cap."""
from itertools import product
from math import isqrt, prod


# 0..3 index the even group, 4..7 its odd coset, in translation coordinates.
def raw(x, center):
    return prod(2 if a < 4 else (5 if a == b+4 else 1) for a,b in zip(x, center))


def clipped(x, centers, cap):
    w = max(raw(x,c) for c in centers)
    assert cap >= 2**len(x)
    while w > cap:
        assert w % 5 == 0
        w //= 5
    return w


def all_sections(centers, cap):
    n = len(centers[0])
    weights = {x: clipped(x,centers,cap) for x in product(range(8), repeat=n)}
    assert max(weights.values()) <= cap
    assert sum(weights.values()) <= len(centers)*16**n
    flags = set()
    for i in range(n):
        for rest in product(range(8), repeat=n-1):
            row = [weights[rest[:i]+(j,)+rest[i:]] for j in range(8)]
            assert all(a == row[0] for a in row[:4])
            assert all(2*a in (row[0], 5*row[0]) for a in row[4:])
            assert min(row)*28 >= sum(row)
            t = sum(2*a == 5*row[0] for a in row[4:])
            assert prod(row[:4])*5**t == 16*prod(row[4:])
            flags.add(t)
    return n*8**(n-1), flags


def channel_and_neighborhood():
    for word in product(range(8), repeat=2):
        assert sum(raw(word,c) for c in product(range(4),repeat=2)) == 4**2*2**2
    for letter in range(4):
        row = [raw([a],[letter]) for a in range(8)]
        assert sum(row[:4]) == sum(row[4:]) == 8
        assert prod(row[:4]) == 16 and prod(row[4:]) == 5
    # Dominant word with a factor > 2^12 over all competitors.
    x = (4,)*6
    centers = [(k,)*6 for k in range(4)]
    cap = raw(x, centers[0])*64
    assert 5**6 > 2**12
    checks = 0
    for i,j in product(range(6), repeat=2):
        for a,b in product(range(8), repeat=2):
            y = list(x)
            y[i], y[j] = a,b
            assert clipped(y,centers,cap) == raw(y, centers[0])
            checks += 1
    return checks


def large(r):
    t = 6*(r-1).bit_length()
    a = 5 + isqrt(9*r*t-1)
    N = (1 << (r//2))*5**(5*r//16)
    M = N >> (a+r+12+2*t)
    assert M >= 2
    cap = N << (a+6)
    assert cap >= 2**r
    assert (2*cap) <= M << (r+2*a+2*t+20)
    # Union bound on a competing center by Markov at the lower threshold.
    assert (M-1) << (r+a+12+2*t) <= N
    return t, a, M.bit_length()


if __name__ == "__main__":
    print("radius-two changes:", channel_and_neighborhood())
    count, outcomes = 0, set()
    for n in range(1,4):
        for k in range(1,5):
            for kind in range(3):
                centers = [tuple((i*kind+j) % 4 for i in range(n)) for j in range(k)]
                centers.append(centers[0])  # duplicate the first center
                for cap in (2**n, 2**n+1, 3**n, 5**n-1, 5**n):
                    tested, observed = all_sections(centers,cap)
                    count += tested
                    outcomes.update(observed)
    assert outcomes == set(range(5))
    print("sections, enhanced-odd counts:", count, sorted(outcomes))
    for r in (32768, 65537, 131072):
        print("r, t, a, list bit length:", r, *large(r))
