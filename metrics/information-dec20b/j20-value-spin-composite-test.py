"""Exact finite checks for the quadratic-null construction. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from functools import cache


def lift():
    # Small odd moduli. Use a separate integer lift on each visible column,
    # and all possible shifts from a fixed set. Also test violating words.
    primes = (3, 5)
    levels = (2, 2)
    rows = ((3, 1, -3, -1, -2, 0), (0, -3, 2, 4, -4, -1))
    n = len(rows[0])
    modulus = prod(primes)

    def crt(values):
        return next(k for k in range(modulus)
                    if all((k - a) % p == 0 for a, p in zip(values, primes)))

    target = crt([-a for a in levels])
    base = [crt(col) for col in zip(*rows)]
    cases = exact = outside = good = 0
    for z in product(range(-2, 3), repeat=n):
        coeff = [b + modulus * d for b, d in zip(base, z)]
        if (sum(coeff) - target) % 2:
            continue
        for x in product((-1, 1), repeat=n):
            cases += 1
            residual = sum(a*b for a, b in zip(coeff, x)) - target
            cuts = [sum(a*b for a, b in zip(row, x)) + h for row, h in zip(rows, levels)]
            assert (residual % modulus == 0) == all(v % (2*p) == 0
                                                    for v, p in zip(cuts, primes))
            if residual:
                continue
            exact += 1
            penalties = [v*(v-2*p) for v, p in zip(cuts, primes)]
            assert min(penalties) >= 0
            valid = all(v in (0, 2*p) for v, p in zip(cuts, primes))
            assert (sum(penalties) == 0) == valid
            outside += not valid
            good += valid
    assert min(good, outside) > 0
    return cases, exact, good, outside


@cache
def wick(left, right):
    if min(left, right) < 0:
        return Counter()
    if left == 0:
        if right % 2:
            return Counter()
        return Counter({0: prod(range(1, right, 2))})
    out = Counter()
    for k, v in wick(left-2, right).items():
        out[k] += (left-1)*v
    for k, v in wick(left-1, right-1).items():
        out[k+1] += right*v
    return out


def coefficients():
    assert wick(3, 3) == {1: 9, 3: 6}
    assert wick(4, 4) == {0: 9, 2: 72, 4: 24}
    assert 9*12-72*2+24*3 == 9*4
    terms = [degs for v in range(1, 5)
             for degs in product(range(3, 7), repeat=v)
             if sum(degs) % 2 == 0 and sum(degs)//2-v <= 2]
    assert sorted(set(tuple(sorted(d)) for d in terms)) == [
        (3, 3), (3, 3, 3, 3), (3, 3, 4), (3, 5), (4,), (4, 4), (6,)]
    for h in range(2, 102):
        p = F(1, 1+h*h)
        assert [p*h**k + (1-p)*F(-1, h)**k for k in range(4)] == [
            1, 0, 1, h-F(1, h)]
    for n in range(3, 131):
        p = [(F(comb(n, i), 2**n), F(n-2*i, n)) for i in range(n+1)]
        assert sum(q*r**4 for q, r in p) == F(3*n-2, n**3)
        assert sum(q*((n*r)**3-(3*n-2)*n*r)**2 for q, r in p) == 36*comb(n, 3)
        # Leading trace subtraction rounded to 3n in the expansion.
        assert sum(q*(r**3-3*r/n)**2 for q, r in p) == F(36*comb(n, 3)+4*n, n**6)
    return len(terms), 100, 128


def prefixes():
    # Four random raw weights on a 3-point space, including one zero Z.
    weights = [(0, 0, 0), (1, 3, 0), (3, 0, 1), (1, 1, 1)]
    normalizers = [F(sum(w), 3) for w in weights]
    cases = 0
    for t in range(1, 9):
        for s in range(t+1):
            total = F(0)
            for word in product(range(3), repeat=s):
                raw = [prod(w[i] for i in word) for w in weights]
                mass = sum(z**t for z in normalizers)
                density = sum(z**t * r/z**s for z, r in zip(normalizers, raw) if z)/mass
                assert density <= max(normalizers)**(t-s)*sum(raw)/mass
                total += density
                cases += 1
            assert total == 3**s
    return cases


if __name__ == "__main__":
    print("lift cases, equalities, feasible, excluded", lift())
    print("degree lists, heights, dimensions", coefficients())
    print("prefixes", prefixes())
