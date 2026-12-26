"""Exact polynomial tests of Chebyshev extrapolation and four-square products."""
from fractions import Fraction as Q
from math import comb, cos, pi, prod
from random import Random


def mul(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def chebyshev(k):
    # Coefficients in t of T_j(1-t/k^2).
    x = [1, Q(-1, k*k)]
    terms = [[1], x]
    while len(terms) < k:
        z = [2*b for b in mul(x, terms[-1])]
        for i, v in enumerate(terms[-2]):
            z[i] -= v
        terms.append(z)
    return terms[:k]


def rule(k):
    # For degrees below 2k the mean over the k cosine nodes is the
    # constant Fourier coefficient, computed exactly over the rationals.
    mean = [Q(k**(2*j)*comb(2*j, j), 2**j) for j in range(2*k)]
    alpha, d = [], [0]*k
    for i, poly in enumerate(chebyshev(k)):
        a = sum(Q(v, j+1)*((-1)**(j+1)-mean[j+1]) for j, v in enumerate(poly))
        alpha.append(a)
        for j, v in enumerate(poly):
            d[j] += (2 if i else 1)*a*v
    # d(t) is k times the weight at t. No rounded nodes in this test.
    assert abs(alpha[0])+2*sum(map(abs, alpha[1:])) <= 30*k**3
    for j in range(1, k+1):
        assert mean[j]+j*sum(v*mean[j-1+i] for i, v in enumerate(d)) == (-1)**j
    return alpha, d, mean


def check_products():
    rng = Random(15981)
    tests = 0
    for k in range(1, 33):
        alpha, d, mean = rule(k)
        # Numerical spot check of weights from the recurrence. Exact
        # checks below use the rational mean, not these cosines.
        weights = [(alpha[0]+2*sum(float(a)*cos(j*(i+.5)*pi/k)
                                    for j, a in enumerate(alpha) if j))/k
                   for i in range(k)]
        assert min(weights) >= -30*k*k
        r = 64*k**4
        for _ in range(3):
            b = [rng.randrange(1, 10) for _ in range(k)]
            a = [r*t+rng.randrange(10) for t in b]
            # Sum over the distinguished factor j, integrating over the
            # Chebyshev nodes by the exact mean. Restore the k in d.
            lhs = 0
            for j in range(k):
                rest = [1]
                for l in range(k):
                    if l != j:
                        rest = mul(rest, [a[l], b[l]])
                special = [b[j]*u for u in d]+[0]
                special[0] += Q(a[j]-r*b[j], k)+Q(r*b[j], k)
                special[1] += Q(b[j], k)
                lhs += sum(u*v for u, v in zip(mul(special, rest), mean))
            assert lhs == prod(u-v for u, v in zip(a, b))
            tests += 1
    print("exact monomial tests", sum(range(1, 33)), "exact product tests", tests)


def quat(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def check_carry():
    rng = Random(258)
    norm = lambda z: sum(a*a for a in z)
    v = (1, 0, 0, 0)
    for _ in range(500):
        x = tuple(rng.randrange(-7, 8) for _ in v)
        u = quat(v, x)
        assert norm(u) == norm(v)*norm(x)
        v = u
    print("four-square products", 500)


if __name__ == "__main__":
    check_products()
    check_carry()
