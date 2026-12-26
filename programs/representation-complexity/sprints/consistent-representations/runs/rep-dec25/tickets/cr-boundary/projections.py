"""Exact finite controls for projections.md. Only the standard library is needed."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

# These entries are the specified five-point law divided by sqrt(2).
# Complex arithmetic here uses Gaussian integers, checked below 2**53.
PHASE = (0, 0, 0, 0, 1, -1, 1j, -1j)


def norm2(z):
    a, b = z.real, z.imag
    assert int(a) == a and int(b) == b and max(abs(a), abs(b)) < 2**51
    return int(a)**2 + int(b)**2


def direct_fourth():
    # Every pair of draws of two 2-by-2 cores with one common bond of size 2.
    # Weights count repeated zeros without enumerating 8**8 draws.
    single = [(v, 4**v.count(0)) for v in product(set(PHASE), repeat=4)]
    total = second = fourth = product4 = 0
    for (a, b, c, d), w in single:
        for (e, f, g, h), u in single:
            # Two inputs on the flags, vec(1, i, 0, 1) and vec(1, 0, 0, 0).
            x = a*e+b*f
            y = x+1j*(a*g+b*h)+c*g+d*h
            mass = w*u
            total += mass
            second += mass*2*norm2(y)  # (sqrt(2)^2/sqrt(2))^2
            fourth += mass*4*norm2(y)**2
            product4 += mass*4*norm2(x)**2
    assert total == 8**8 and second == 3*total
    # Unnormalized reduced purity 3**2 - 2*|det|**2 = 7.
    assert fourth == (2*9+2*7//2)*total
    assert product4 == 3*total
    print("Two-site core pairs:", len(single)**2, "moments:", second//total,
          fourth//total, product4//total)


def boundary_sum():
    cases = 0
    for v in range(1, 9):
        for parent in (lambda i: i-1, lambda i: (i-1)//2, lambda i: 0):
            rates = [1+(i % 3) for i in range(1, v)]
            z = sum(prod(F(1, h) if bits[parent(i)] != bits[i] else 1
                         for i, h in enumerate(rates, 1))
                    for bits in product(range(2), repeat=v))
            assert z == 2*prod(1+F(1, h) for h in rates)
            cases += 1
    # Closing a triangle invalidates the independent-edge enumeration.
    z = sum(F(1, 2)**sum(bits[i] != bits[i-1] for i in range(3))
            for bits in product(range(2), repeat=3))
    assert z == F(7, 2) and z != 2*F(3, 2)**3
    print("Tree sums:", cases, "triangle:", z)


def two_state(n, h, count, noisy):
    # Source of cr-homogeneous/binary.md with detection 1 or 1/2.
    # A separate Kraus matrix unit for each transition copy keeps all
    # arithmetic integral after suppressing common normalization constants.
    rng = Random(27182 + int(noisy))
    matrix = (((12, 6), (6, 4)), ((1, 7), (7, 9)))
    def copies(x, b, a):
        raw = matrix[x][b][a]
        return 2*raw+13 if noisy else raw

    truth = [(1, 1)]
    for _ in range(n):
        truth = [tuple(sum(copies(x, b, a)*p[a] for a in range(2))
                       for b in range(2))
                 for p in truth for x in range(2)]
    mass = list(map(sum, truth))
    assert sum(mass) == 2*(104 if noisy else 26)**n
    proposed = [0]*len(truth)
    maximum = 0
    for _ in range(count):
        prefixes = [(1, 1)]
        for i in range(n):
            left = 2 if i == 0 else 2*h
            right = 2 if i == n-1 else 2*h
            # The same random table is used on every occurrence in every word.
            # The flags can include x, since the observed output is fixed.
            cores = [[[sum(rng.choice(PHASE) for _ in range(copies(x, b % 2, a % 2)))
                       for a in range(left)] for b in range(right)] for x in range(2)]
            maximum = max(maximum, left, right)
            prefixes = [[sum(u*v for u, v in zip(row, p)) for row in core]
                        for p in prefixes for core in cores]
        for j, y in enumerate(prefixes):
            proposed[j] += norm2(sum(y))
    assert maximum == 2*h
    p = [F(x, sum(mass)) for x in mass]
    q = [F(y, sum(proposed)) for y in proposed]
    tv = sum(abs(x-y) for x, y in zip(p, q))/2
    chi = sum((x-y)**2/x for x, y in zip(p, q))
    budget = (2*(1+F(1, h))**(n-1)-1)/count
    assert 4*tv*tv <= chi <= budget
    print("Replacement:", F(int(noisy), 2), "words:", 2**n, "width:", maximum,
          "terms:", count, "TV:", float(tv), "chi-square:", float(chi),
          "budget:", float(budget))


if __name__ == "__main__":
    direct_fourth()
    boundary_sum()
    for noisy in (False, True):
        two_state(5, 2, 256, noisy)
