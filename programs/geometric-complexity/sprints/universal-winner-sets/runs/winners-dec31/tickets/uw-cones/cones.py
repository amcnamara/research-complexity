"""Finite integer checks of displayed scores. No LP or rank routine."""
from itertools import combinations, count, islice, product
from math import isqrt


def primes(n):
    return list(islice((p for p in count(2)
                        if all(p % t for t in range(2, isqrt(p) + 1))), n*n + 1))


def canonical(n):
    r = n.bit_length() - 1
    k = 1 << r
    # S has its high bits zero. Tag entries use bit 0 for the indicator.
    P = primes(n)
    S = range(k)
    used = {(p, x % p, j) for x in S for p in P for j in range(n+1)
            if not j or x & (1 << (j-1))}
    unused = [(p, k % p, 0) for p in P if p > k][:n]
    assert len(unused) == n and used.isdisjoint(unused)
    for x in range(1 << n):
        w = -sum((p, x % p, j) not in used for p in P for j in range(n+1)
                 if not j or x & (1 << (j-1)))
        v = -(x >> r).bit_count()
        # Test all sign choices at the midpoint by the worst absolute change.
        movement = sum(x % p == a for p, a, _ in unused)
        if x in S:
            assert (w, v, movement) == (0, 0, 0)
        else:
            assert w <= -1 and v <= -1 and n*(w+v) + movement < 0


def check(n, S):
    r = n.bit_length() - 1
    k = 1 << r
    c = r + 1
    d = n - c - r
    P = primes(n)
    assert len(S) == k and max(S) < 1 << n
    prefixes = {s >> (n-c) for s in S}
    beta = next(b for b in range(1 << c) if b not in prefixes)
    occupied = {p: {s % p for s in S} for p in P}
    # A tag times one mismatching prefix literal.
    private = {}
    for s in S:
        p = next(p for p in P if all(s % p != t % p for t in S - {s}))
        h = ((s >> (n-c)) ^ beta).bit_length()-1
        private[s] = p, h
    raw = [(1,) + tuple((x >> (r+i)) & 1 for i in range(d))
           for x in range(1 << n)]
    fibers = {}
    for x, a in enumerate(raw):
        mismatch = (x >> (n-c)) ^ beta
        u = -mismatch.bit_count() * sum(x % p not in occupied[p] for p in P)
        assert (u == 0) == (not mismatch or x in S)
        if u:
            assert u <= -1
            continue
        corr = [s for s, (p, h) in private.items()
                if x % p == s % p and (mismatch >> h) & 1]
        assert corr == ([x] if x in S else [])
        b = a + tuple(i*j for i, j in combinations(a[1:], 2))
        if corr:
            z = raw[corr[0]]
            z = z + tuple(i*j for i, j in combinations(z[1:], 2))
            b = tuple(i-j for i, j in zip(b, z))
        fibers.setdefault(b, set()).add(x)
    assert len(fibers) == 1 + 2**d
    assert all(len(F) == k for F in fibers.values())
    assert fibers[(0,)*(1+d*(d+1)//2)] == S
    checks = 0
    for mask in product((0, 1), repeat=d-1):
        flags = (1,) + mask
        prices = (-1,) + flags + tuple(-a*b for a, b in combinations(flags, 2))
        for b, F in fibers.items():
            price = sum(i*j for i, j in zip(prices, b))
            if F == S:
                assert price == b[0] == 0
                continue
            t = sum(i*j for i, j in zip(b[1:d+1], flags))
            assert -2*price == (t-1)*(t-2) and 2*price - b[0] < 0
            if not b[1]:
                assert (price == 0) == (t in (1, 2))
                if t == 0:
                    assert price == -1
            checks += 1
    return len(raw), checks


if __name__ == "__main__":
    for n in range(2, 10):
        canonical(n)
    words = checks = lists = 0
    for n in (7, 9, 10, 11, 12):
        k = 1 << (n.bit_length()-1)
        for S in (set(range(k)), {i*6 for i in range(k)},
                  {(i+1)*((1 << n)//(k+1)) for i in range(k)},
                  {1 << i for i in range(k)}):
            w, t = check(n, S)
            words += w
            checks += t
            lists += 1
    print("8 canonical comparisons,", lists, "lists,", words, "word incidences,", checks, "base tests")
