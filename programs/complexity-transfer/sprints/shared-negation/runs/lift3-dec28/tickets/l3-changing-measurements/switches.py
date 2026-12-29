"""Finite identities in the two-switch example. All words are tiny."""
from collections import Counter
from itertools import product
from math import isqrt


def parity(x, y):
    return (x & y).bit_count() & 1


def apply(rows, x):
    return sum(parity(row, x) << j for j, row in enumerate(rows))


def instance():
    # Two times, two payload bits. With these Kronecker arrays F_x
    # ranges over all two by four matrices and Z over all two by two.
    N, R, d = 8, 4, 2
    G = tuple(1 << (j % 4) for j in range(N))
    U = (15, 240)
    E = (1, 2, 1, 2)
    D = (3, 12)
    # Bottom coordinates X,B,A,S,J,Y,H, in order.
    ob, oa, os, oj, oy, oh = N, N+R, N+R+d, N+R+2*d, N+R+3*d, N+R+4*d
    stats = Counter()
    for z, i, c in product(range(16), (1, 2), range(1, 4)):
        seen = Counter()
        for x in range(256):
            a = apply(E, c)
            b = apply(D, z & a)
            active = b & ((1 << i)-1)
            coefficients = apply(G, c | (active << d))
            payload = apply(U, x & coefficients)
            seen[payload] += 1

            # Sum the actual enabled columns with the proposed forced
            # coefficients, without invoking the bilinear formula.
            prefix = 0
            for k in range(N):
                if coefficients >> k & 1:
                    prefix ^= 1 << k
                    if x >> k & 1:
                        prefix ^= apply(U, 1 << k) << oy
            for j in range(R):
                if a >> j & 1:
                    prefix ^= 1 << (ob+j)
                    if z >> j & 1:
                        prefix ^= apply(D, 1 << j) << os
            for j in range(d):
                if c >> j & 1:
                    prefix ^= ((1 << (oa+j)) ^ apply(G, 1 << j)
                               ^ (apply(E, 1 << j) << ob))
                if active >> j & 1:
                    prefix ^= (1 << (os+j)) ^ apply(G, 1 << (d+j))
            assert prefix == ((c << oa) ^ ((b ^ active) << os) ^ (payload << oy))
            stats['prefix requests'] += 1
            for u in range(4):
                final = prefix
                for j in range(d):
                    if j >= i and b >> j & 1:
                        final ^= 1 << (os+j)
                    final ^= (1 << (oj+j)) ^ (((c >> j) & 1) << (oa+j))
                    if payload >> j & 1:
                        final ^= (1 << (oy+j)) ^ (((u >> j) & 1) << oh)
                hit = final == 3 << oj
                assert hit == (parity(u, payload) == 0)
                stats['hits' if hit else 'misses'] += 1
        assert set(seen.values()) == {64} and len(seen) == 4
    for h, k in product(range(1, 16), repeat=2):
        if h != k:
            counts = Counter((apply(U, x & apply(G, h)), apply(U, x & apply(G, k)))
                             for x in range(256))
            assert len(counts) == 16 and set(counts.values()) == {16}
            stats['independent pairs'] += 1
    for name, count in sorted(stats.items()):
        print(name, count)


def dimensions():
    steps = 0
    for ell in (16, 17, 23, 32, 61, 128, 255, 512, 1024):
        P = 1 << ell
        M = 16*P
        for b in (1, ell):
            d = P//(128*b)
            A = 32*b*d + 16*d + 4*d
            assert d >= 1 and A <= P
            for g in range(16, ell+1):
                m = M + 2*g
                for dual in (0, 1):
                    r, a, K = ((M-2*g+1, 4*g, M-5*g+1-A) if dual
                               else (m, g, M-g-A))
                    F = 2*M-K-(2*A-d+a+g-1)
                    assert F >= M-2*P-5*g
                    assert r-K == A+3*g
                    assert M//3-K < -g and M//3+r-K-F < -g
                    assert (1+isqrt(9*M-1))**2 >= 9*M
                    for delta in (0, g//2, g-1):
                        enabled = K + A + a + delta
                        for e in (0, 1):
                            T = 2*M-enabled if dual else enabled
                            nullity = T+a+delta-m+e if dual else a+delta
                            assert M <= T < M+g and g <= nullity <= 7*g
                            if dual:
                                assert nullity == 3*g-1+e
                            steps += 1
    print("lift cases", steps)


if __name__ == "__main__":
    instance()
    dimensions()
