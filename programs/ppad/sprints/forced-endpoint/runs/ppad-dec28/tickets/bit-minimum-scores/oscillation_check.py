"""Exact small tests for precision.md and oscillation.md."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def powers(base, degree):
    return [base**h / factorial(h) for h in range(degree + 1)]


def multiply(a, b):
    return [sum(a[j]*b[h-j] for j in range(h+1)) for h in range(len(a))]


def block_series():
    # Formal real exponential series. Substitution t -> i*t gives the
    # characteristic function. We test truncation by total sign degree.
    count = 0
    degree = 7
    for blocks in (1, 2, 3):
        weights = [Q(1, 4**j) for j in range(blocks)]
        for positives in product(range(4), repeat=blocks):
            zero = [Q(0)] * (degree+1)
            poly = {0: powers(Q(0), degree)}
            value = Q(0)
            for a, pos in zip(weights, positives):
                value += a*(2*pos - 3)
                positive, negative = [powers(z, degree) for z in (a, -a)]
                even = [(x+y)/2 for x, y in zip(positive, negative)]
                odd = [(x-y)/2 for x, y in zip(positive, negative)]
                for i in range(3):
                    nxt = defaultdict(lambda: zero.copy())
                    for r, row in poly.items():
                        for shift, series, sign in ((0, even, 1),
                                                   (1, odd, 1 if i < pos else -1)):
                            term = multiply(row, series)
                            for h, num in enumerate(term):
                                nxt[r+shift][h] += sign*num
                    poly = nxt
            for h, target in enumerate(powers(value, degree)):
                assert sum(row[h] for row in poly.values()) == target
                assert all(row[h] == 0 for r, row in poly.items()
                           if r > h or (r-h) % 2)
                count += 1
    return count


def joint_projection():
    count = 0
    for n in range(1, 5):
        for kept in product(range(n+1), repeat=3):
            for degrees in product(range(n+1), repeat=3):
                left = prod(comb(a, r) for a, r in zip(kept, degrees))
                right = prod(comb(n, r) for r in degrees)
                assert left*n**sum(degrees) <= right*max(kept)**sum(degrees)
                count += 1
    return count


def amplifier():
    count = 0
    for h in range(1, 6):
        grid = [Q(2)**j for j in range(-h, h+1)]
        for x in [Q(i, 32) for i in range(1, 32*2**h+1)]:
            if x < grid[0]:
                continue
            good = prod(1+x/a for a in grid)
            other = prod(1-x/a for a in grid)
            assert good >= 1 and good >= 3*abs(other)
            for repeat in (1, 2, 3):
                m = 2*repeat*len(grid)
                assert x**m * (3*other)**(2*repeat) <= x**m * good**(2*repeat)
                count += 1
    return count


def contrast():
    # Squared distances to a complex root. Cross multiply the squared
    # ratio bound for both directions using rational arithmetic.
    count = 0
    for a, b, q in product(range(-9, 10), range(-6, 7), range(9)):
        u = Q(1, 2**q)
        x, y = (a+u)**2+b*b, (a-u)**2+b*b
        # max/min <= (r+u)^2/(r-u)^2 for r^2=a^2+b^2
        # iff |x-y|*(r^2+u^2) <= (x+y)*2*r*u.
        r2 = a*a+b*b
        assert (x-y)**2*(r2+u*u)**2 <= 4*r2*u*u*(x+y)**2
        count += 1
    return count


def exponents():
    n, k, centers, window, guard = 80, 22, 22, 23, 19
    cap = k + centers
    budget, degree = 2*window, n-k
    m = n-budget
    local = window + degree//2
    repeat = m-guard
    assert cap > n//2 and cap < budget < 3*n//5
    assert window > centers and 2*local == budget+degree
    assert budget < local < m+guard < n
    assert repeat+centers+k == degree+1
    assert n - 2*33 + centers+k == degree
    return cap, budget, local, m+guard, degree, repeat+centers+k


if __name__ == "__main__":
    print("series", block_series())
    print("three-block projections", joint_projection())
    print("amplifier comparisons", amplifier())
    print("root comparisons", contrast())
    print("exponents over 80", exponents())
