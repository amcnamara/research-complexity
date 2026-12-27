"""Exact counts for the low weight bits, independently of any circuit search."""
from math import comb, factorial, prod
from random import Random

from check import mobius


def digits(a):
    return [1 << i for i in range(a.bit_length()) if a >> i & 1]


def valuation(x):
    assert x > 0
    return (x & -x).bit_length() - 1


def check_count(n, k, count):
    q, a = divmod(n, k)
    r = 1 + a.bit_count()
    assert valuation(count) == q - 1
    cost = sum(n >> j for j in range(1, k.bit_length()))
    assert n - r - valuation(count) == cost
    lower = q * (k - 1) + a // 2
    assert cost - lower == sum(a >> j for j in range(2, k.bit_length()))
    assert (lower == cost) == (a <= 3)
    if q >= 2:
        assert lower - (n // 2 + k - 2) == (q - 2) * (k // 2 - 1)


def dense(rng):
    tests = 0
    for k in (2, 4, 8, 16):
        for n in range(k, 17):
            for _ in range(3):
                ones = [1] * (1 << n)
                for d in [k] + digits(n % k):
                    anf = [rng.getrandbits(1) if i.bit_count() < d
                           else int(i.bit_count() == d) for i in range(1 << n)]
                    mobius(anf, n)
                    ones = [x & y for x, y in zip(ones, anf)]
                check_count(n, k, sum(ones))
                tests += 1
    print("independent dense lower layers on the full cube", tests)


def partial_symmetry(rng):
    # Alterations depend on up to six named variables and the remaining
    # weight. A product of a named monomial with e_j on the suffix has
    # degree at most |mask| + j, even when j is not a power of two.
    tests = 0
    for k in (2, 4, 8, 16, 32, 64):
        for q in (1, 2, 3, 4, 7):
            for a in sorted({0, 1, k//2, k-1, min(4, k-1), rng.randrange(k)}):
                n = q*k+a
                b = min(6, n)
                outputs = []
                for d in [k] + digits(a):
                    terms = []
                    for _ in range(12):
                        mask = rng.getrandbits(b)
                        if mask.bit_count() < d:
                            j = rng.randrange(min(n-b+1, d-mask.bit_count()))
                            terms.append((mask, j))
                    outputs.append((d, terms))
                count = 0
                for prefix in range(1 << b):
                    polys = [(d, [j for mask, j in terms if prefix & mask == mask])
                             for d, terms in outputs]
                    for t in range(n-b+1):
                        w = prefix.bit_count()+t
                        if all((int(bool(w & d)) + sum((t & j) == j for j in js)) % 2
                               for d, js in polys):
                            count += comb(n-b, t)
                check_count(n, k, count)
                tests += 1
    print("asymmetric prefix and weight-dependent suffix", tests)


def partitions():
    tests = 0
    for s in range(1, 8):
        k = 1 << s
        for n in range(k, 6*k+1):
            q, a = divmod(n, k)
            denom = factorial(k)**q * factorial(q) * prod(factorial(d) for d in digits(a))
            count, rem = divmod(factorial(n), denom)
            assert not rem and count % 2 == 1
            # For unaltered outputs use the sum over all ordinary weights
            # in the all-one fibre of the selected places.
            expected = k | a
            check_count(n, k, sum(comb(n, i) for i in range(n+1)
                                  if (i & expected) == expected))
            tests += 1
    print("unordered partition and unaltered joint counts", tests)


def controls():
    # At n=20 the scalar count alone misses the desired 17. With e4 the
    # exact valuation drops, more than paying for the extra output.
    for n, k in ((12, 4), (20, 8)):
        scalar = sum(comb(n, i) for i in range(n+1) if i & k)
        joint = sum(comb(n, i) for i in range(n+1) if i & k and i & 4)
        assert (valuation(scalar), valuation(joint)) == ((2, 2) if k == 4 else (4, 1))
        print("n, k, count for e_k, count including e4", n, k, scalar, joint)
    # Degree three is not a power of two. Complementary triples have
    # ten unordered partitions, and the count at six has excess valuation.
    assert comb(6, 3) == 20 and valuation(comb(6, 3)) == 2


def residues():
    # Tollisen-Lengyel, section 3 (4), with period 2*k. The source's
    # quotient is floor(n/(2*k)), whereas here q is floor(n/k).
    comparisons = systems = cases = 0
    for k in (2, 4, 8, 16, 32, 64, 128):
        for n in range(2*k, 6*k):
            q, a = divmod(n, k)
            period = 2*k
            left = [0] * period
            for j in range(n+1):
                left[j % period] += comb(n, j)
            right = [0] * period
            for mask in range(k):
                if mask & a == mask:
                    for high in (0, k):
                        right[(mask + high + (k//2)*(q % 2)) % period] += 1 << (q-1)
            assert [c % (1 << q) for c in left] == right
            required = k + a
            for pattern in range(2*k):
                if pattern & required == pattern:
                    weight = sum(left[j] for j in range(period) if j & required == pattern)
                    assert valuation(weight) == q-1
                    systems += 1
            comparisons += period
            cases += 1
    print("lengths, congruence coefficients, prescribed patterns", cases, comparisons, systems)


if __name__ == "__main__":
    random = Random(12272026)
    controls()
    dense(random)
    partial_symmetry(random)
    partitions()
    residues()
