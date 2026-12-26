"""Reproduce the one-pair faces and test the two-direction gate formula."""
from functools import cache
from itertools import product
from math import comb


@cache
def functions(n):
    # Concatenate two ordered increasing cofactors.
    if not n:
        return ((0,), (1,))
    prev = functions(n - 1)
    return tuple(a + b for a in prev for b in prev
                 if all(x <= y for x, y in zip(a, b)))


def below(x):
    return [x ^ (1 << i) for i in range(x.bit_length()) if x >> i & 1]


def monotone(f):
    return all(f[y] <= f[x] for x in range(len(f)) for y in below(x))


def price(g, n):
    best = 1 << (2 * n + 2)
    for h in functions(n):
        chain = [0] * len(g)
        lo = hi = 0
        for x, (gx, hx) in enumerate(zip(g, h)):
            if hx != gx:
                chain[x] = 1 + max((chain[y] for y in below(x)), default=0)
            if hx:
                lo += all(not h[y] for y in below(x))
            else:
                hi += all(
                    h[x | (1 << j)] for j in range(n) if not x >> j & 1)
        best = min(best, (1 + min(lo, hi)) *
                   sum(comb(n, j) for j in range(max(chain) + 1)))
    return best


def guard(x):
    return bool(x & 3) and (x & 12) == 12


def gates():
    good = 0
    for a in functions(4):
        for b in functions(4):
            if any(u > v for u, v in zip(a, b)):
                continue
            f = [a[x] if guard(x) else b[x] for x in range(16)]
            if not monotone(f):
                continue
            assert all(f[x] == (b[x & ~3] or (b[x] and a[x | 12]))
                       for x in range(16))
            good += 1
    return good


def faces():
    seen = 0
    for fix in product((-1, 0, 1), repeat=4):
        words = [x for x in range(16) if all(v < 0 or x >> i & 1 == v
                                            for i, v in enumerate(fix))]
        hits = len(set(words) & {5, 6, 9, 10})
        p = price(tuple(map(guard, words)), fix.count(-1))
        assert 4 * p >= 2 * hits
        seen += 1
    return seen


def witnesses():
    # A representative of each possible pair of distinct orientations,
    # indexed by Hamming distance. Check the free positions in both pools.
    seen = 0
    for k in range(1, 65):
        for t in range(k):
            for dist in range(1, k - t + 1):
                assert (k - t - dist) + 2 * t < 2 * k
                assert 2 * (k - 1) >= t and k >= t
                assert (1 << (k - t)) * sum(comb(4*k, j) for j in range(t + 1)) >= 1 << k
                seen += 1
    return seen


if __name__ == "__main__":
    print("compatible branch pairs", gates())
    print("coordinate faces", faces())
    print("witness parameter triples", witnesses())
