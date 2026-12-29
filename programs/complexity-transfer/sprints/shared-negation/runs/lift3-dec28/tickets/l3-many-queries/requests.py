"""Finite structural tests for an aligned exchange. No search over instances."""
from collections import Counter
from itertools import product
from math import prod

N, V, D, S = 3, 2, 4, 3
H = 2*N
G = H+1
X = G+1
TH = X+D
SIG = TH+1
R = SIG+2
DELTA = R
B = DELTA+D
Z = B+V
Y = Z+3
stats = Counter()


def bit(j):
    return 1 << j


def tag(v, z):
    # Injective base tags. Use one protected coordinate per bit in the proof.
    return ((z >> 1) << 1) ^ (v * (z & 1))


def columns(i_star, v_star, k, a, b):
    for i in range(N):
        yield bit(2*i) ^ (((i*2)+1) << Z) ^ (bit(2*i+1) if i == i_star else 0)
        next_pos = 2*i+3 if i+1 < N else H
        yield bit(2*i+1) ^ bit(next_pos)
    yield bit(H) ^ bit(B+v_star)
    yield bit(G) ^ ((0 if k is None else bit(k)) << DELTA)
    for j in range(D):
        yield bit(X+j) ^ bit(DELTA+j) ^ (bit(TH) if b == j else 0)
    yield bit(TH) ^ ((a+1) << SIG) ^ (0 if a < 0 else bit(Y+a))
    yield bit(SIG)
    yield bit(SIG+1)
    for j in range(DELTA, Y+S):
        yield bit(j)


def projection(x, v):
    if v is None:
        return x
    old = (x >> X) % bit(D)
    d = (x >> DELTA) % bit(D)
    return (x ^ ((old ^ d) << DELTA) ^ ((old ^ d ^ tag(v, (x >> Z) % 8)) << X)
            ^ ((x >> (B+v)) % 2 << G))


def check():
    differences = {}
    for i0, v0, k, a, b in product(range(N), range(V), (None, *range(D)),
                                   range(-1, S), range(D)):
        cs = list(columns(i0, v0, k, a, b))
        for v in (None, *range(V)):
            # A lower unit triangular leading system is preserved after
            # clearing earlier pivot rows. Include the actual tail order.
            reduced = []
            for j, col in enumerate(cs):
                value = projection(col, v)
                for i, prior in enumerate(reduced):
                    if value & bit(i):
                        value ^= prior
                assert value % bit(j+1) == bit(j)
                reduced.append(value)
                stats["pivots"] += 1
        for v, i in product(range(V), range(N)):
            gamma = (i0, v0) == (i, v)
            x = tag(v, 2*i+1) ^ (bit(k) if gamma and k is not None else 0)
            theta = (x >> b) & 1
            # The explicit combination given in the proof, including the fingerprint.
            row = cs[2*i]
            if i == i0:
                for j in range(i, N):
                    row ^= cs[2*j+1]
                row ^= cs[H]
            if gamma:
                row ^= cs[G]
            for j in range(D):
                if bit(j) & x:
                    row ^= cs[X+j]
            if theta:
                row ^= cs[TH]
                for j in range(2):
                    if bit(j) & (a+1):
                        row ^= cs[SIG+j]
            assert projection(row, v) % bit(R) == bit(2*i)
            assert (row >> X) % bit(D) == x
            expected = bit(a) if a >= 0 and theta else 0
            assert row >> Y == expected
            if a >= 0:
                differences[a, b, v0, i0, k, v, i] = expected
            stats["queries"] += 1
        for j in range(D):
            row = cs[X+j]
            if j == b:
                row ^= cs[TH] ^ ((a+1) << SIG)
            assert row % bit(R) == bit(X+j)
            assert row >> Y == (bit(a) if a >= 0 and j == b else 0)
            stats["coefficients"] += 1
    for (a, b, v0, i0, k, v, i), y in differences.items():
        if k is None:
            continue
        other = differences[a, b, v0, i0, None, v, i]
        for d in range(S):
            assert ((other ^ y) >> d) % 2 == (a == d and b == k and (v0, i0) == (v, i))
            stats["identity_cells"] += 1
    assert stats["identity_cells"] == (S*D*N*V)**2
    for bits in range(1, 11):
        base = [sum(7 << (3*j) for j in range(bits) if i >> j & 1)
                for i in range(1 << bits)]
        assert len({word ^ (bit(k) if k >= 0 else 0)
                    for word in base for k in range(-1, 3*bits)}) == len(base)*(1+3*bits)
        stats["tag_balls"] += len(base)
    # Exact survival in a uniform outage, then the product upper bound.
    for p in range(2, 30):
        for e, r in product(range(1, p), repeat=2):
            numerator = prod(max(0, p-r-j) for j in range(e))
            denominator = prod(p-j for j in range(e))
            assert numerator * p**e <= denominator * (p-r)**e
            stats["outages"] += 1
    print(dict(stats))


if __name__ == "__main__":
    check()
