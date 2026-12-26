"""Finite harmonic extension and coefficient tests. No proof search."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod


def layer(m, u):
    return [sum(1 << i for i in a) for a in combinations(range(m), u)]


def harmonic(x, j):
    return prod(((x >> (2*i)) & 1) - ((x >> (2*i+1)) & 1) for i in range(j))


def transposition(x, i, j):
    if ((x >> i) ^ (x >> j)) & 1:
        return x ^ (1 << i) ^ (1 << j)
    return x


def transfer():
    instances = 0
    for m in (6, 8, 10):
        for u in range(1, m//2+1):
            source = layer(m, u)
            for j in range(u+1):
                rate = F(j*(m+1-j), m)
                for x in source:
                    total = sum(harmonic(transposition(x, a, b), j)
                                for a in range(m) for b in range(m))
                    assert (total + m*m*harmonic(x, j)) == 2*m*(m-rate)*harmonic(x, j)
                for v in range(1, m):
                    lo, hi = (u, v) if u <= v else (m-u, m-v)
                    factor = prod(F(r, r-j) for r in range(lo+1, hi+1))
                    for y in layer(m, v):
                        related = [x for x in source if (x & y).bit_count() == min(u, v)]
                        averaged = F(sum(harmonic(x, j) for x in related), len(related))
                        assert averaged*factor == harmonic(y, j)
                        instances += 1
    print("subset and superset reconstructions", instances)
    # If the inverse is omitted, H=x0-x1 at {0,2} is read as one half.
    assert F(harmonic(1, 1)+harmonic(4, 1), 2) == F(1, 2) != harmonic(5, 1)


def powers(m, degree, p):
    # Lazy transposition eigenvalues. Check the separation in the proof.
    rates = [F(j*(m+1-j), m) for j in range(degree+1)]
    roots = [(1-x/m)**(m//(4*degree)) for x in rates]
    assert all(roots[j-1]-roots[j] >= F(1, 32*degree) for j in range(1, degree+1))
    # Invert rate by (M+1)J = M*x + J^2 using nonnegative coefficients.
    root = [F(0), F(m, m+1)]
    for i in range(2, p+1):
        root.append(sum(root[k]*root[i-k] for k in range(1, i))/(m+1))
    b = [F(1)]+[F(0)]*p
    for r in range(m//2+1, m//2+4):
        for i in range(1, p+1):
            b[i] += sum(root[k]*b[i-k] for k in range(1, i+1))/r
    assert all(t >= 0 for t in b)
    radius = F(m, 8)
    cap = prod(F(r, r-2*radius) for r in range(m//2+1, m//2+4))
    assert sum(t*radius**i for i, t in enumerate(b)) <= cap
    for j, x in enumerate(rates):
        exact = prod(F(r, r-j) for r in range(m//2+1, m//2+4))
        error = exact-sum(t*x**i for i, t in enumerate(b))
        assert 0 <= error <= cap*(x/radius)**(p+1)
    # Check recovering powers of the generator from polynomial coefficients.
    weights = [F((-2)**j, j+1) for j in range(degree+1)]
    moments = [sum(w*x**i for x, w in zip(rates, weights)) for i in range(p+1)]
    coeff = [F(comb(m, i), (-m)**i)*moments[i] for i in range(p+1)]
    assert all(abs(moments[i]) <= p**i*abs(coeff[i]) for i in range(p+1))
    print("spectral and inverse series checks", m, degree, p)


if __name__ == "__main__":
    transfer()
    for d in (1, 3, 5):
        powers(64, d, 24)
