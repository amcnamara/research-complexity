"""Exact small-cube checks for the biased level calculation and prefix argument."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod

N = 3
FULL = (1 << N) - 1
WORDS = range(1 << N)
TABLE = (1 << (1 << N)) - 1


def subsets(mask):
    return [x for x in WORDS if x & mask == x]


def mobius(f, j):
    return sum((-1)**((j ^ x).bit_count()) * (f >> x & 1) for x in subsets(j))


@lru_cache(None)
def degree(f):
    return max([0] + [j.bit_count() for j in WORDS if mobius(f, j)])


def restrict(f, live, exterior):
    return sum(((f >> (x | exterior)) & 1) << x for x in subsets(live))


def probability(x, mask, rho):
    return rho**x.bit_count() * (1-rho)**(mask ^ x).bit_count()


@lru_cache(None)
def mass(f, mask, rho):
    # Use unnormalized products, then divide by their squared norms.
    u = rho*(1-rho)
    on = [(x, probability(x, mask, rho)) for x in subsets(mask) if f >> x & 1]
    out = {}
    for j in subsets(mask):
        coeff = sum((w * prod(((x >> i & 1)-rho) for i in range(N) if j >> i & 1)
                     for x, w in on), Fraction())
        out[j] = coeff**2 / u**j.bit_count()
    assert sum(out.values()) == sum(w for x, w in on)
    t = max([0] + [j.bit_count() for j in subsets(mask) if mobius(f, j)])
    for j in subsets(mask):
        if j.bit_count() == t:
            assert out[j] == u**t * mobius(f, j)**2
    return out


def projection():
    tests = 0
    for rho in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
        for f in range(TABLE+1):
            global_mass = mass(f, FULL, rho)
            for live in WORDS:
                outside = FULL ^ live
                actual = [Fraction()] * (N+1)
                predicted = [Fraction()] * (N+1)
                for x in subsets(outside):
                    local = mass(restrict(f, live, x), live, rho)
                    for j, val in local.items():
                        actual[j.bit_count()] += probability(x, outside, rho) * val
                for j, val in global_mass.items():
                    predicted[(j & live).bit_count()] += val
                assert actual == predicted
                tests += len(actual)
    return tests


def prefixes():
    # All restrictions of literals are signed literals or constants.
    pos = tuple(sum(1 << x for x in WORDS if x >> i & 1) for i in range(N))
    literals = pos + tuple(TABLE ^ x for x in pos) + (0, TABLE)
    clauses = list(product(literals, repeat=2))
    tests = reached = 0
    for cnf in product(clauses, repeat=3):
        a = TABLE
        seen = set()
        for clause in cnf:
            current = running_or = 0
            for lit in clause:
                prev = current
                running_or |= lit
                current = a & running_or
                assert current == (prev | (lit & (a ^ prev)))
                assert degree(current) <= max(degree(a), degree(prev)) + 1
                seen.add(degree(current))
            a = current
        for t in range(1, degree(a)+1):
            assert t in seen
            reached += 1
        tests += 1
    return tests, reached


if __name__ == "__main__":
    print("level identities", projection())
    print("CNFs, thresholds reached", prefixes())
