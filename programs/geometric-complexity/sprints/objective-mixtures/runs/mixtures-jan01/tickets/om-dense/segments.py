"""Exact arithmetic checks of the two-mask factors, independent of any solver."""
from fractions import Fraction as F
from itertools import combinations, product

BITS = (0, 1)


def labels(k, subset):
    return tuple(int(i in subset) for i in range(k))


def weight(a):
    return 1 + F(sum(x << i for i, x in enumerate(a)), 2**len(a))


def loss(s, t, x, v):
    j = sum(i*b for i, b in zip(x, v))
    return t*(1-s) + (s-t)*j + j*(j-1)//2


def check_replacement(k):
    checks = 0
    xs = list(product(BITS, repeat=k))
    for a, g, v, s, t in product(xs, xs, xs, BITS, BITS):
        err = [int(i != j) for i, j in zip(a, g)]
        terms = [loss(s, t, g, v)]
        terms.extend(err[i] + (s-t)*(a[i]-g[i])*v[i] for i in range(k))
        terms.extend(err[i]+err[j]+(a[i]*a[j]-g[i]*g[j])*v[i]*v[j]
                     for i, j in combinations(range(k), 2))
        assert min(terms) >= 0
        assert sum(terms) == loss(s, t, a, v) + k*sum(err)
        checks += 1
    return checks


def check_row(a, b, theta):
    k = len(a)
    scale = k * (1 << (k + 4))
    eta = F(1, 1 << (k + 3))
    p = [(1-theta)*x + theta*y for x, y in zip(a, b)]
    sigma = sum(min(q, 1-q) for q in p) / (2*k)
    assert theta/k <= sigma <= theta/2
    j = int(1-2*theta < eta)
    d0 = [2*q-1 for q in p]
    d1 = [(1-theta)*(2*x-1)*weight(a)+theta*(2*y-1)*weight(b)
          for x, y in zip(a, b)]
    chosen = (d0, d1)[j]
    A = tuple(int(d > 0) for d in chosen)
    assert min(map(abs, chosen)) >= eta
    assert A in (a, b)
    B, alpha, beta = (b, 1-theta, theta) if A == a else (a, theta, 1-theta)
    assert beta <= 4*theta
    patterns = 0
    for i, (x, y, q) in enumerate(zip(A, B, p)):
        U, V = int(q > 0), int(q < 1)
        assert x+y == U+1-V
        assert (2*U-1)*(q-sigma) >= theta/k
        assert (2*V-1)*(1-q-sigma) >= theta/k
        coeffs = (d0[i], d1[i], q-sigma, 1-q-sigma)
        for pat in product(BITS, repeat=4):
            actual = scale*sum(max(c, 0)-c*t for c, t in zip(coeffs, pat))
            z = pat[j]
            w = max(0, min(1, pat[2]+1-pat[3]-z))
            assert actual >= k*(alpha*abs(x-z) + beta*abs(y-w))
            patterns += 1
    # A fractional column with losing and tied interval coordinates.
    u = [F((i+1) % 4, 3) for i in range(k)]
    v = [F((i+3) % 5, 4) for i in range(k)]
    R = (1 + sum(u) + sum(v)) / (2*k)
    h = [R*F(i % 3, 2) for i in range(k)]
    support = -sigma + sum(max(q-sigma, 0)+max(1-q-sigma, 0) for q in p)
    score = sum(q*u[i]+(1-q)*v[i]+(2*q-1)*h[i]-q*R for i, q in enumerate(p))
    slack = sum(abs(q-sigma)*abs(u[i]-int(q > 0))
                + abs(1-q-sigma)*abs(v[i]-int(q < 1))
                + max(2*q-1, 0)*(R-h[i])+max(1-2*q, 0)*h[i]
                for i, q in enumerate(p))
    assert support == score + slack
    positives = 0
    for i, l in combinations(range(k), 2):
        c = (1-theta)*(a[i]+a[l]-3*a[i]*a[l])+theta*(b[i]+b[l]-3*b[i]*b[l])
        z = F((i+3*l) % 5, 5)
        assert max(c, 0) - c*z == max(c, 0)*(1-z)+max(-c, 0)*z
        positives += c > 0
    if k >= 24:
        assert F(101*positives, 100*(k*(k-1)//2)) < F(3, 4)
    return patterns, j, int(A != a)


def check_caps(r):
    k = 3*r
    d = k*(k-1)//2
    # Actual normalized Cauchy rows, checking even the largest permitted set.
    limit = 25*r*r//8
    for i in range(1, d+1):
        row = [F(1, 200*d+i+j) for j in range(1, d+1)]
        denom = sum(row)
        assert max(row)*d <= F(101, 100)*denom
        assert sum(row[:limit]) < F(3, 4)*denom
    for j in range(r+1):
        union = 4*r*r-j*(r+j)-(r-j)**2
        assert union <= limit
    return d


def rows():
    for r in (2, 8):
        k = 3*r
        if r == 2:
            masks = [labels(k, m) for m in combinations(range(k), r)]
            pairs = list(combinations(masks, 2))
        else:
            # One fixture at each intersection size, plus the smallest
            # possible positive difference between the two weighted labels.
            pairs = [(labels(k, range(r)), labels(k, range(r-j, 2*r-j)))
                     for j in range(r)]
            pairs.append((labels(k, (0, *range(2, r+1))),
                          labels(k, (1, *range(2, r+1)))))
        yield pairs[0][0], pairs[0][0], F(0)
        for a, b in pairs:
            for t in (F(1, 2**(k+8)), F(1, 3), F(1, 2)-F(1, 2**(k+6)), F(1, 2)):
                yield a, b, t
                yield b, a, t


if __name__ == "__main__":
    print("target replacements", check_replacement(5))
    fixtures = list(rows())
    print("rows, local patterns, weighted choices, second chosen",
          len(fixtures), *map(sum, zip(*(check_row(*row) for row in fixtures))))
    print("dense caps at r=8", check_caps(8))
