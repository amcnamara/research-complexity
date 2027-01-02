"""Exact tests for duplicate differences on both sides of a separator."""
from fractions import Fraction as F
from itertools import product
from math import comb


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def rank(a):
    p = 0
    a = [[F(x) for x in row] for row in a]
    for j in range(len(a[0])):
        above = next((i for i in range(p, len(a)) if a[i][j]), None)
        if above is None:
            continue
        a[p], a[above] = a[above], a[p]
        for i in range(p+1, len(a)):
            k = a[i][j]/a[p][j]
            a[i] = [x-k*y for x, y in zip(a[i], a[p])]
        p += 1
    return p


def bitlist(n, width):
    return [(n >> j) & 1 for j in range(width)]


def gram(w):
    # Equal digits at zero, then all carries of a unit. Can be repeated
    # on either axis while a different forbidden edge stays negative.
    def vector(x, y):
        return bitlist(x, w) + bitlist(y, w)
    basis = [vector(2**j, 2**j) for j in range(w)]
    for j in range(1, w):
        basis.append([x-y for x, y in zip(vector(2**j, 2**j-1), vector(1,0))])
    matrix = [[-2*dot(x,y) for x in basis] for y in basis]
    assert rank(matrix) == 2*w-1
    return len(basis)


def low(T, value, q):
    w = T.bit_length()-1
    pbits, qbits = bitlist(q+value, w+1), bitlist(q, w)
    a = [b-F(1,2) for b in pbits[:-1]]
    b = [x-F(1,2) for x in qbits]
    r = F(0)
    coefficients = []
    rebuilt = [0]*(2*w+1)
    for j, (aj, bj) in enumerate(zip(a,b)):
        r = (r+aj-bj)/2
        E, D = bj+r, -r
        coefficients.extend((E, D))
        rebuilt[j] += E-D
        rebuilt[j+1] += D
        rebuilt[w+1+j] += E+D
    assert rebuilt == a+[pbits[-1]-F(value,T)]+b
    assert max(map(abs,coefficients)) <= F(3,2)
    return coefficients


def averages():
    cases = 0
    for w in range(1, 8):
        T = 1 << w
        for v in range(T+1):
            coeff = [low(T, v, q) for q in range(T)]
            assert not any(map(sum, zip(*coeff)))
            cases += len(coeff)
    return cases


def discounts():
    # Even after the orientations are selected the active response can
    # vary arbitrarily. Test unequal offsets and a centered coefficient.
    scores = [-9, -2, 0, 1, 6]
    cases = 0
    for a, b, x, y in product(scores, repeat=4):
        hi, lo = max(a,b), min(a,b)
        c = F(hi+lo, 2)

        def price(u):
            return max(0, hi+u)+max(0,-lo-u)

        assert price(x) >= abs(x+c)
        assert price(y) >= abs(y+c)
        for z in (F(-3, 2), F(-1, 4), F(0), F(5, 4)):
            assert z*x-z*y == z*(x+c)-z*(y+c)
            assert 2*abs(z*x-z*y) <= 4*(price(x)+price(y))
            cases += 1
    return cases


def paths():
    steps = 0
    for v in range(256):
        for q in range(256-v):
            x, y = v+q, q
            while y:
                i = y.bit_length()-1
                bit = 1 << i
                old = x, y
                if x & bit:
                    x, y = x-bit, y-bit
                elif x & (2*bit):
                    x, y = x-bit, y-bit
                else:
                    x, y = x+bit, y+bit
                count = (x ^ old[0]).bit_count()+(y ^ old[1]).bit_count()
                assert x-y == v and max(x,y) < 256 and count in (2,3)
                steps += 1
            assert x == v
    return steps


def budget():
    tested = 0
    for m in (4, 16, 31, 257, 8192):
        g = comb(4*m-1, 2)
        b = (1000*(m+1)**2).bit_length()
        k = 12*m
        d = comb(k, 2)
        t = (4*(g+4)*100*m-1).bit_length()+b
        J = 2*g*(t-b)
        L = 8*(8*J).bit_length()
        assert 4*J*F(3,4)**L <= F(1,2)
        W = t+1+(2*m+2).bit_length()
        R = 8*J*L
        slots = d*d*k*(d-1)//W
        a = (slots*k*k)//(16*m*R)
        assert a > 0 and k*k >= (4*m-1)*(k+2*R*a//slots)
        tested += 1
    return tested


if __name__ == "__main__":
    print("One-edge mixed ranks", [gram(w) for w in range(1, 10)])
    print("Centered encodings", averages())
    print("Paired discounts", discounts())
    print("Single-edge steps", paths())
    print("Selection budgets", budget())
