"""Check the fixed-question restriction and the message inequality on tiny fields."""
from fractions import Fraction as F
from itertools import product


def product_form(u, v, q):
    # Multiply two linear forms, reversing the second one.
    a, b = u
    c, d = v
    return a*d % q, (a*c+b*d) % q, b*c % q


def gates(q, h):
    # One public matrix T with T e_0 = e_1, T e_1 = 0.
    # The only selection and observer-set hit is row zero in column zero.
    zero = (0, 0)
    e = (1, 0)
    base = product_form(e, e, q)
    unit = product_form(e, (0, 1), q)
    assert base == (0, 1, 0) and unit == (1, 0, 0)
    checks = 0
    for x, y in product(product(range(q), repeat=h), repeat=2):
        phi = list(base)
        for u, v in zip(x, y):
            r, ty = (0, u), zero
            ttr, obs = (u, 0), (0, v)
            left = product_form(ttr, obs, q)
            right = product_form(r, ty, q)
            phi = [(a+b-c) % q for a, b, c in zip(phi, left, right)]
        dot = sum(u*v for u, v in zip(x, y)) % q
        for b in range(q):
            w = [(v+b*u) % q for v, u in zip(base, unit)]
            assert (phi == w and w[1] == 1) == (dot == b)
            checks += 1
    return checks


def partitions(n):
    """One representative of every partition, ignoring message names."""
    if n == 0:
        yield ()
        return
    bit = 1 << (n-1)
    for blocks in partitions(n-1):
        yield blocks + (bit,)
        for j, block in enumerate(blocks):
            yield blocks[:j] + (block | bit,) + blocks[j+1:]


def messages(q, h):
    points = list(product(range(q), repeat=h))
    n = len(points)
    rows = [[q * (sum(a*b for a, b in zip(x, y)) % q == t) - 1
             for y in points for t in range(q)] for x in points]
    cost = {}
    for mask in range(1, 1 << n):
        block = [r for i, r in enumerate(rows) if mask >> i & 1]
        deviations = list(map(sum, zip(*block)))
        assert sum(deviations) == 0
        assert sum(z*z for z in deviations) == len(block)*n*q*(q-1)
        # Independent choice of a decoder sign at each message and question.
        cost[mask] = sum(map(abs, deviations))
    checked = 0
    for blocks in partitions(n):
        score = sum(cost[mask] for mask in blocks)
        assert score**2 <= len(blocks)*n*q * n*n*q*(q-1)
        if 3*score >= 2*n*n*(q-1):
            assert 9*len(blocks)*q*q >= 4*n*(q-1)
        checked += 1
    return len(cost), checked


def four_bits():
    """All binary hyperplanes in dimension three and all two-bit differences."""
    vectors = range(8)
    keep = F(53, 128)
    dot = lambda a, b: (a & b).bit_count() % 2
    worst = F(0)
    checked = 0
    for normal in range(1, 8):
        inside = [v for v in vectors if not dot(v, normal)]
        a, b = inside[1:3]
        for ra, rb in product(range(4), repeat=2):
            diff = {0: 0, a: ra, b: rb, a ^ b: ra ^ rb}
            # A message pair tests every combination inside the hyperplane.
            short = long = 0
            for u, v, ell in product(vectors, vectors, range(4)):
                if any(z in diff and dot(ell, diff[z]) for z in (u, v, u ^ v)):
                    continue
                if u in diff and v in diff:
                    long += 1
                else:
                    short += 1
            passed = (long**2 + 2*long*short + keep*short**2) / 256**2
            if ra or rb:
                assert passed < F(1, 3)
                worst = max(worst, passed)
            else:
                assert passed == F(7, 16) + F(9, 16)*keep > F(2, 3)
            checked += 1
    formula = F(23, 32)**2 - (1-keep)*F(9, 16)*F(3, 4)**2
    assert worst == formula
    print("restriction tests", checked, "true", F(7, 16) + F(9, 16)*keep, "worst false", worst)


if __name__ == "__main__":
    four_bits()
    for q, h in [(2, 2), (2, 3), (3, 2), (5, 2)]:
        print("field", q, "columns", h, "gate cases", gates(q, h))
        if q**h <= 9:
            print("nonempty subsets and partitions", messages(q, h))
