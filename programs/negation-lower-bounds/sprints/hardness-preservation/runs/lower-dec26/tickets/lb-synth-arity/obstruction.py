"""Exact finite checks for obstruction.md. No optimization routines."""
from itertools import product
from random import Random


def small():
    # Low four bits are the expensive variables. The next five are anchors.
    def rule(x):
        scaled = 3 * (x & 15).bit_count() + 2 * (x >> 4).bit_count()
        return scaled > 8 or any((x & t) == t for t in (3, 12, 112))

    ones = 0
    for x in range(512):
        weight = 3 * (x & 15).bit_count() + 2 * (x >> 4).bit_count()
        assert weight >= 6 if rule(x) else weight <= 8
        ones += rule(x)
        for i in range(9):
            assert not rule(x) or rule(x | (1 << i))
    for i in range(9):
        assert any(rule(x) != rule(x ^ (1 << i)) for x in range(512))
    # Each tested pair occurs on an exact yes or no word.
    assert all(not rule(p | (1 << i)) for p in (5, 6, 9, 10) for i in range(4, 9))
    assert not rule(480)
    attempts = tight = 0
    for coeff in product(range(1, 4), repeat=9):
        a, b, c, d = coeff[:4]
        z = coeff[4:]
        yes = min(a+b, c+d, sum(z[:3]))
        no = max(max(a, b) + max(c, d) + max(z), sum(z[1:]))
        assert no-yes >= 2
        attempts += 1
        tight += no-yes == 2
    return ones, attempts, tight


def example(n):
    # Simulate the full cube up to symmetry in the anchors, including
    # all sixteen selector patterns. Weight units are 1/n.
    tested = 0
    for mask in range(1 << n):
        value = sum(n+i for i in range(n) if mask >> i & 1)
        j = 2*n - value//n
        assert 0 <= j <= 2*n
        for selector in range(16):
            allowed = (selector & 3) == 3 or (selector & 12) == 12
            for k in range(2*n+2):
                score = value + n * (k+selector.bit_count())
                bit = score > n*(2*n+3) or (score >= n*(2*n+2) and allowed)
                if k == j and selector in (3, 12, 5, 10):
                    assert bit == (selector in (3, 12))
                if mask == 0 and k == j+1 and selector in (5, 10):
                    assert not bit
                tested += 1
    return tested


def variation(n, v, units):
    # The anchor mean b is the integer 'units' divided by m.
    m = 2*n+1
    errors = [m*n*a - units*(n+i) for i, a in enumerate(v)]
    plus = [i for i in range(n) if errors[i] >= 0]
    minus = [i for i in range(n) if errors[i] < 0]

    def compensated(indices):
        return (m*sum(v[i] for i in indices)
                + units*(2*n-sum(n+i for i in indices)//n))

    osc = compensated(plus) - compensated(minus)
    budget = max(osc, units)
    assert sum(map(abs, errors)) <= n*(budget + units)
    assert 32*budget >= n*m
    if 4*units >= n*m:
        return False
    t = (n*m+4*units-1)//(4*units)
    assert 2*t <= n
    assert all(4*(abs(a)+abs(b)) >= n*m for a, b in zip(errors, errors[t:]))
    assert 16*sum(map(abs, errors)) >= n*n*m
    return True


def grids():
    rng = Random(20261226)
    checked = shifted = 0
    for n in (4, 5, 8, 12, 33, 67, 128, 511, 1024):
        m = 2*n+1
        for k in range(250):
            units = rng.randrange(m, (n+1)*m) if k % 2 else rng.randrange(m, n*m//4+1)
            den = m*n
            v = [(units*(n+i)+den//2)//den for i in range(n)]
            if k % 3 == 0:
                v = [max(1, a+rng.randrange(-2, 3)) for a in v]
            shifted += variation(n, v, units)
            checked += 1
    return checked, shifted


if __name__ == "__main__":
    print("nine-bit accepts, integral tests, tight row gaps", small())
    print("grid words modulo anchor symmetry", sum(example(n) for n in (4, 5, 8, 10)))
    print("variation tests, using paired differences", grids())
