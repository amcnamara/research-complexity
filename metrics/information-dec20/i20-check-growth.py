"""Independent finite obstruction for 7b9334440 and checks of the center count."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement as tuples, product
from math import prod


def functional():
    # Signed measure on the four-dimensional grid, coordinates numbered 0..3.
    mu = defaultdict(F)
    for a, b in product((-1, 1), repeat=2):
        mu[a, b, a, b] += 1
    for i, c in enumerate((5, 8, 8, 5)):
        for x, y in enumerate((1, -4, 6, -4, 1), start=-2):
            p = [0]*4
            p[i] = x
            mu[tuple(p)] += F(c*y, 24)
    for i, j, c in ((0, 1, 4), (2, 3, 4), (1, 2, 4), (0, 3, -1)):
        for x, y in product((-1, 0, 1), repeat=2):
            p = [0]*4
            p[i], p[j] = x, y
            mu[tuple(p)] += F(c*(3*x*x-2)*(3*y*y-2), 4)
    return {p: q for p, q in mu.items() if q}


def polynomial(p):
    a, b, c, d = p
    # Apply the order-three central map to (a,b,1), test on (c,d,1).
    return ((1+a*a)*c*c + (a*a+b*b)*d*d + (1+b*b)
            - 2*(a*b*c*d + a*c + b*d))


def check_moment_matrix():
    mu = functional()
    assert all(len(p) == 4 and max(map(abs, p)) <= 2 for p in mu)
    assert sum(q*polynomial(p) for p,q in mu.items()) == -1
    norm = sum(map(abs, mu.values()))
    assert norm < 2**12
    powers = [t for k in range(3) for t in tuples(range(4), k)]
    assert len(powers) == 15
    matrix = [[sum(w*prod(p[i] for i in a+b) for p,w in mu.items())
               for a in powers] for b in powers]
    # Exact completion of squares, allowing singular trailing restrictions.
    rank = 0
    while matrix:
        pivot, *v = matrix[0]
        assert pivot >= 0 and (pivot or not any(v))
        if pivot:
            rank += 1
        matrix = [[matrix[i+1][j+1] - (a*b/pivot if pivot else 0)
                   for i, a in enumerate(v)] for j, b in enumerate(v)]
    print("dual points", len(mu), "mass norm", norm, "PSD rank of moment matrix", rank)


def chains(size):
    """Check all small grid chains, primitive and nonprimitive steps."""
    cube = set(product(range(size), repeat=4))
    for h in product(range(-2, 3), repeat=4):
        if h == (0,)*4:
            continue
        starts = [p for p in cube if tuple(x-y for x,y in zip(p,h)) not in cube]
        assert len(starts) <= sum(map(abs, h))*size**3
        covered = set()
        for p in starts:
            while p in cube:
                assert p not in covered
                covered.add(p)
                p = tuple(x+y for x,y in zip(p,h))
        assert covered == cube


def budget():
    # Uniform exponent inequalities using n <= 2^n, n >= 1.
    # The constants below are exponents per n unless indicated otherwise.
    k = 512
    m = 32*k
    assert 4*8*k == m and m == 2**14
    assert 81**2 + 2*(2+m) <= 2**16*m and 16+14+2 <= 32 <= m//4
    assert 3*7**5 <= 2**18  # 2*7^(4n+1)+1 <= (3*7^5)^n
    assert 6**3 < 2**(256-16-3*77)
    assert 625*16*3 <= 2**15 and 15+1+18 < 77 < k
    assert 4*2 <= 6*2**1 and 1+1+256+200 <= k
    assert 8*k >= 200 and 30 < 2**(200-12)
    # L <= (6*m+3)*n.  4L <= 2^m(n) with m(n)=m*n.
    assert 4*(6*m+3) <= 2**19 and 19+1 <= m
    assert 2*(1+m+10*(6*m+3))+m <= 124*m <= 2**21
    print("uniform exponent margins passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_moment_matrix()
    for size in (2, 3, 4, 5):
        chains(size)
    print("2496 complete direction and grid checks")
    budget()
