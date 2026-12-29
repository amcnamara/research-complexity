"""Replay the simultaneous formula using integer counts and binomial products."""

from functools import cache
from math import comb


@cache
def H(z):
    return 0 if not z else (z % 2) + 4 * H((z + 1) // 4)


def profiles(q):
    for z in range(-3 * q, 3 * q):
        for B in range(max(z, 0), 3 * q):
            for F in range(max(-z - 1, 0), min(3 * q, 3 * max(z, -1 - z) + 2) - B):
                yield B, F, 4 * q + z


def formula(b, f, a, x, y, w, u):
    return (1 + x + w + a * (x + y) +
            (1 + u) * (f + a + (b + f) * a + x + y + w)) % 2


def evaluate(q, B, F, W):
    return formula(B // q % 2, F // q % 2, W // q % 2,
                   B // (2*q), F // (2*q), W // (2*q) % 2,
                   (B + H(W + q)) // q % 2)


# A polynomial is the set of triples with odd coefficient.
ONE = {(0, 0, 0)}


def product(*args):
    r = ONE
    for a in args:
        p = set()
        for i, j, k in r:
            for x, y, z in a:
                p ^= {(i | x, j | y, k | z)}
        r = p
    return r


def digit_bit(q, p):
    """Order p in H(W + q), shifted back to W by Vandermonde."""
    return {(0, 0, j) for j in range(p + 1) if comb(q + p // 3, p - j) % 2}


def shifted(q):
    # Coefficient of order q in the generating series of B + H(W+q).
    parts = {0: ONE}
    p = 1
    while p <= q:
        for i, terms in list(parts.items()):
            if i + p <= q:
                parts[i+p] = product(terms, digit_bit(q, p))
        p *= 4
    result = set()
    for i, terms in parts.items():
        result ^= product({(q-i, 0, 0)}, terms)
    return result


def expansion(q):
    b, f, a = {(q, 0, 0)}, {(0, q, 0)}, {(0, 0, q)}
    x, y, w = {(2*q, 0, 0)}, {(0, 2*q, 0)}, {(0, 0, 2*q)}
    return ONE ^ x ^ w ^ product(a, x ^ y) ^ product(
        ONE ^ shifted(q), f ^ a ^ product(b ^ f, a) ^ x ^ y ^ w)


def test_expansion(q, p, rows):
    @cache
    def C(x, j):
        return comb(x, j) % 2
    for B, F, W in rows:
        actual = sum(C(B, i) * C(F, j) * C(W, l) for i, j, l in p) % 2
        assert actual == (W >= 4*q), (q, B, F, W)


def main():
    for z in range(-10000, 10001):
        value = H(z)
        assert (0 <= value <= 2*z) if z >= 0 else (-z <= value <= -3*z-2)
        assert value == sum(p for p in (4**i for i in range(9)) if (z+p//3) & p)
    total = equalities = 0
    supply = [0] * 4
    for q in (1, 2, 4, 8, 16, 32, 64):
        p = expansion(q)
        assert max(sum(t) for t in p) == 3*q
        if q <= 16:
            test_expansion(q, p, profiles(q))
        for B, F, W in profiles(q):
            z = W - 4*q
            counts = (F+z+1, B, B-z, F)
            assert min(counts) >= 0 and sum(counts) == 2*(B+F)+1
            assert evaluate(q, B, F, W) == (z >= 0)
            assert 3*abs(2*z+1) >= sum(counts)
            total += 1
            equalities += 3*abs(2*z+1) == sum(counts)
            for i, count in enumerate(counts):
                supply[i] += count > 0
        print(q, len(p), 'binomial products')
    print(total, 'profiles,', equalities, 'equalities, supply counts', supply)


if __name__ == '__main__':
    main()
