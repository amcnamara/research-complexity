"""Independent output, mixed-difference and restriction checks. No gate search."""
from itertools import combinations, product
from math import comb
from random import Random

from check import gram, rank
from counts import digits, valuation


def upper(n, p):
    return p - 1 + sum((n-p) >> i for i in range(1, p.bit_length()))


def evaluate(word, p):
    """One carry column at even degree, a product at odd degree."""
    if p == 1:
        return sum(word) & 1, 0
    if p & 1:
        value, cost = evaluate(word[:-1], p-1)
        return value & (sum(word) & 1), cost+1
    pool, carries = list(word), []
    while len(pool) >= 3:
        x, y, z = pool.pop(), pool.pop(), pool.pop()
        pool.append(x ^ y ^ z)
        carries.append(x ^ ((x ^ y) & (x ^ z)))
    if len(pool) == 2:
        carries.append(pool[0] & pool[1])
    value, cost = evaluate(carries, p//2)
    return value, cost+len(carries)


def all_degrees():
    tests = 0
    for n in range(1, 13):
        for word in product((0, 1), repeat=n):
            for p in range(1, n+1):
                assert evaluate(word, p) == (comb(sum(word), p) & 1, upper(n, p))
                tests += 1
    print("one-output circuits through 12, all words and degrees", tests)


def groups():
    # Partitions of the binary places of a, including the empty case.
    def groupings(items):
        if not items:
            yield ()
            return
        first, *rest = items
        for tail in groupings(rest):
            yield (first,) + tail
            for i, d in enumerate(tail):
                yield tail[:i] + (first+d,) + tail[i+1:]

    tests = 0
    for k in (2, 4, 8, 16, 32):
        for n in range(k, 5*k):
            q, a = divmod(n, k)
            for parts in groupings(digits(a)):
                n1 = sum(comb(n, i) for i in range(n+1) if i & k and
                         all(comb(i, d) % 2 for d in parts))
                assert valuation(n1) == q-1
                assert upper(n, k) + sum(d.bit_count()-1 for d in parts) == n-q-len(parts)
                tests += 1
            if n >= 2*k:
                assert upper(n, n-k) == n-2
                for i in range(n+1):
                    assert comb(i, n-k) % 2 == (comb(i//k, q-1)*comb(i % k, a)) % 2
    print("grouped lower output counts", tests)


def derivative_coefficients(rng):
    # One bit of a Python integer per input. Directly sum over x_v=0.
    n, k = 20, 8
    full = (1 << (1 << n)) - 1
    x = [(full // (1 + (1 << (1 << j)))) << (1 << j) for j in range(n)]

    def term(indices):
        b = full
        for j in indices:
            b &= x[j]
        return b

    def perturb(d):
        b = 0
        for _ in range(12):
            b ^= term(rng.sample(range(n), rng.randrange(d)))
        return b

    f = int.from_bytes(bytes(sum(bool((8*i+j).bit_count() & k) << j for j in range(8))
                             for i in range(1 << (n-3))), "little")
    assert f.bit_count() == sum(comb(n, j) for j in range(n+1) if j & k)
    f ^= perturb(k)

    def mixed(I):
        y = f
        for i in I:
            w = (y ^ (y >> (1 << i))) & (full ^ x[i])
            y = w ^ (w << (1 << i))
        return f & y

    # Two quartics with zero total parity. Only one has odd pair incidence.
    witness = [(a, b, 4, 5) for a in (0, 1) for b in (2, 3)]
    invisible = list(product((0, 1), (2, 3), (4, 5), (6, 7)))
    trials = ones = 0
    for d in range(4, 8):
        t = d-3
        families = [[tuple(range(d))], [tuple(sorted(rng.sample(range(n), d)))
                                        for _ in range(39)]]
        if d == 4:
            families += [witness, invisible]
        for family in families:
            h = perturb(d)
            for Q in family:
                h ^= term(Q)
            count = (f & h).bit_count()
            if d == 4:
                assert count % 4 == (2 * len(family)) % 4
            found = 0
            for i in range(n):
                I = {(i+j) % n for j in range(t)}
                z = mixed(I) & h
                for v in range(n):
                    observed = (z & (full ^ x[v])).bit_count() & 1
                    predicted = sum(v not in Q and I - {v} <= set(Q) for Q in family) % 2
                    assert observed == predicted
                    trials += 1
                    found += observed
            if family == witness:
                assert found > 0
            if family == invisible:
                assert found == 0
            ones += found
    print("direct mixed coefficients, nonzero", trials, ones)


def alternate():
    # Count the disjoint contributions by j names in I inherited by f.
    tests = 0
    for k in (2, 4, 8, 16, 32, 64, 128):
        for a in range(k//2):
            t = a+1
            n = 2*k+a
            obtained = 0
            for j in range(t):
                parity = comb(2*k-t-j, k-t) % 2
                assert parity == int(j == 0)
                obtained += comb(t-1, j)*comb(n-t, 2*k-t-j)*parity
            assert obtained % 2 == 1
            assert upper(n, k) == n-2-(2*a).bit_count()
            tests += 1
    # Just beyond the range the highest layer need not avoid I.
    assert comb(2*8-5-4, 8-5) % 2 == 1
    print("alternate place tests", tests)


def cuts(rng):
    tests = 0
    for n in (6, 12, 20, 36):
        for t in (1, 2, 3):
            for _ in range(50):
                # Independent equations with identity pivot columns.
                normals = [(1 << j) | (rng.getrandbits(n-t) << t) for j in range(t)]
                basis = [(1 << i) | sum(((row >> i) & 1) << j
                                         for j, row in enumerate(normals))
                         for i in range(t, n)]
                assert rank(gram(basis)) == n - 2*t + rank(gram(normals))
                tests += 1
    print("dual rank identities", tests)


if __name__ == "__main__":
    random = Random(2709)
    all_degrees()
    groups()
    derivative_coefficients(random)
    alternate()
    cuts(random)
