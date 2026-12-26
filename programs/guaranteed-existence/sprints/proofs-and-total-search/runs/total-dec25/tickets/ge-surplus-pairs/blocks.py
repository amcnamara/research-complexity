"""Exact calibration, row deletion and interpolation checks. Standard library only."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, perm, prod


def table(R, i, j):
    """R^2 times (8). Zero denotes an empty hole."""
    if i == j == 0:
        return R**2
    if i*j == 0:
        return -2*R
    return 8 - 4*R*(i == j)


def sets(R):
    for i in range(1, R+1):
        yield (i,)
    for mask in range(1 << R):
        yield (0,) + tuple(i+1 for i in range(R) if mask >> i & 1)


def pair_test(R):
    mass = [0]*3
    for i, j in product(range(R+1), repeat=2):
        mass[len({i, j}-{0})] += table(R, i, j)
    assert mass == [R*R, -8*R*(R-1), 8*R*(R-1)]
    hi = 0
    for U, V in product(sets(R), repeat=2):
        val = sum(table(R, i, j) for i in U for j in V)
        if 0 in U and 0 in V:
            s, t, c = len(U)-1, len(V)-1, len(set(U) & set(V))-1
            assert val == R**2-2*R*(s+t)+8*s*t-4*R*c
        hi = max(hi, abs(val))
    assert hi == R*R
    print(f"R={R} nonempty box tests={(2**R+R)**2} largest modulus={F(hi,R**2)}")


def singleton_test(h):
    R = 2*h-1
    injections = list(permutations(range(1, R+1), h))
    largest = [0]*(h+1)
    for masks in product(sets(R), repeat=h):
        pins = sum(0 not in S for S in masks)
        val = sum(prod(2*(i in S)-(0 in S) for i, S in zip(u, masks))
                  for u in injections)
        largest[pins] = max(largest[pins], abs(val))
    assert all(F(x, len(injections)) <= F(2**k, perm(R, k)) <= 1
               for k, x in enumerate(largest))
    print(f"h={h} singleton maxima by pin count",
          [str(F(x,len(injections))) for x in largest])


def pattern(word):
    ids = {0: 0}
    return tuple(ids.setdefault(i, len(ids)) for i in word)


def extension(n, b):
    """Construct every weight by averaging injections, then copy per pattern."""
    q = min(b, n//2-1)
    h, m = n-2*q, 2*n
    assert q <= 1
    raw = defaultdict(int)
    for labels in permutations(range(1, m), 4*q+h):
        pair = (0,)+labels[:4*q]
        for i, j in product(range(len(pair)), repeat=2):
            prefix = (pair[i], pair[j]) if q else ()
            for bits in product((0, 1), repeat=h):
                tail = tuple(z*a for z, a in zip(bits, labels[4*q:]))
                raw[prefix+tail] += table(4, i, j)*prod(3*z-1 for z in bits)
    den = 16*perm(m-1, 4*q+h)
    assert sum(raw.values()) == den
    by_pattern = {}
    for u in product(range(m), repeat=n):
        assert by_pattern.setdefault(pattern(u), raw[u]) == raw[u]

    total = 0
    for u in product(range(m+1), repeat=n):
        val = by_pattern[pattern(u)]
        if val:
            for i in range(n):
                for j in range(i):
                    if u[i] and u[i] == u[j]:
                        assert j % 2 == 0 and i == j+1 and i < 2*b
        for r in range(1, m+1):
            if r not in u:
                assert val == raw[tuple(i-(i > r) for i in u)]
        total += val
    # Integrate (11) by expanding (2-x)^h and the possible quadratic.
    coeff = (6, -6, 1) if q else (1,)
    integral = sum(F(m*c*comb(h, i)*(-1)**i*2**(h-i), n+i+j)
                   for j, c in enumerate(coeff) for i in range(h+1))
    assert integral == F(total, den)
    print(f"n={n} b={b} words={(m+1)**n} mass={integral}")


def interpolation(h):
    # Invert the moment equations by applying the functional y^a -> x^(h-a)
    # to the Lagrange basis, i.e. x^h times its value at 1/x.
    for x in (F(0), F(1, 4), F(1)):
        nodes = [F(i, h) for i in range(h+1)]
        c = [prod((1-u*x)/(t-u) for u in nodes if u != t) for t in nodes]
        for a in range(h+1):
            assert sum(v*t**a for v, t in zip(c, nodes)) == x**(h-a)
        if x == 1:
            assert c == [0]*h+[1]


if __name__ == "__main__":
    for R in range(4, 9):
        pair_test(R)
    for h in (2, 3):
        singleton_test(h)
    for n in (2, 4):
        for b in range(n//2+1):
            extension(n, b)
    for h in range(1, 13):
        interpolation(h)
    print("Interpolation passed through h=12")
