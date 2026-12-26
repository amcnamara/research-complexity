"""Exact checks of quaternion transport and disk messages, Python 3.12+."""
from fractions import Fraction as F
from itertools import product
from random import Random


def quaternion(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def norm(u):
    return sum(x*x for x in u)


def defect(u):
    return 1-norm(u)


def weight(y):
    # t=1/16. H(y) = (3/512) times the norm of
    # (sqrt(87)/3, 2-y_0, y_1, 0).
    return F(29, 512)+F(3, 512)*((2-y[0])**2+y[1]**2)


def carry(term, y):
    # Rational and sqrt(87) parts of a quaternion, plus a squared scale.
    re, im, w = term
    r = (0, 2-y[0], y[1], 0)
    new_re = tuple(a+29*b for a, b in zip(quaternion(r, re), im))
    new_im = tuple(a+F(1, 3)*b for a, b in zip(quaternion(r, im), re))
    return new_re, new_im, w*F(3, 512)


def energy(term):
    re, im, w = term
    assert sum(a*b for a, b in zip(re, im)) == 0
    return w*(norm(re)+87*norm(im))


def start(value, w):
    assert w >= 0
    return (value, 0, 0, 0), (0, 0, 0, 0), w


def merge(x, y):
    p, a = 1-x[0], x[1]
    q, b = 1-y[0], y[1]
    t = F(1, 16)
    z = (1-t*(p+q+a*b), F(1, 4)*(a+b))
    residual = [start(w, t-9*t*t) for w in (p, q)]
    residual += [start(w, t*t) for w in (p-q, p-a*b, q-a*b)]
    residual += [start(w, 3*t*t) for w in (p*q, p*b, q*a)]
    residual.append(start(p-q, 6*t*t))
    assert defect(z) == (defect(x)*weight(y)+defect(y)*weight(x)
                         + sum(map(energy, residual)))
    return z, residual


def tree(coeffs, word, path, depth, n):
    scale = F(1, 2*16**(n+2-depth))
    if len(coeffs) == 1:
        partial = coeffs[0]*(word & 1)
        m = (1-scale*(partial**2+F(1, n)), F(partial, 4**(n+2-depth)))
        return m, [start(1, defect(m))], partial
    k = 1 if path else len(coeffs)//2
    x, l, a = tree(coeffs[:k], word, path, depth+1, n)
    y, r, b = tree(coeffs[k:], word >> k, path, depth+1, n)
    out, local = merge(x, y)
    terms = local+[carry(v, y) for v in l]+[carry(v, x) for v in r]
    assert sum(map(energy, terms)) == defect(out)
    assert out == (1-scale*((a+b)**2+F(len(coeffs), n)), F(a+b, 4**(n+2-depth)))
    return out, terms, a+b


def linear_test():
    coeffs = [1, -2, 3, -4, 1, -2, 4]
    n = len(coeffs)
    for path, word in product((False, True), range(1 << n)):
        z, terms, d = tree(coeffs, word, path, 0, n)
        twice = sum(map(energy, terms))+(1-z[0])**2+z[1]**2
        assert twice*16**(n+2) == 1+d*d
        assert len(terms) == 9*(n-1)+n
    print("balanced and path, input tests", 2**(n+1), "correction groups", len(terms))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def frob(a):
    return sum(map(norm, a))


def density_pair(x):
    u, v = x
    m = [[1+u, v], [v, 1-u]]
    return [[a/2 for a in row] for row in m], m


def root_test():
    rng = Random(364)
    points = [(F(i, 5), F(j, 5)) for i, j in product(range(-5, 6), repeat=2)
              if i*i+j*j <= 25]
    for _ in range(500):
        x, y = rng.choice(points), rng.choice(points)
        X, a = density_pair(x)
        Y, b = density_pair(y)
        k = [[F(rng.randint(-5, 5)) for _ in range(2)] for _ in range(2)]
        left = mm(mm(mm(k, X), list(zip(*k))), Y)
        value = left[0][0]+left[1][1]
        sq = (frob(mm(mm(b, k), a))+defect(x)*frob(mm(b, k))
              + defect(y)*frob(mm(k, a))+defect(x)*defect(y)*frob(k))
        assert 16*value == sq
        # One-sided join A(y)x with A(y) = (I + complex multiplication by y)/2.
        u, v = x
        p, q = y
        m = (p*u-q*v, p*v+q*u)
        z = tuple((a+b)/2 for a, b in zip(x, m))
        assert defect(z) == (defect(x)+norm(x)*defect(y)/2
                             + norm(tuple(a-b for a, b in zip(x, m)))/4)
    print("two-child root and affine matrix tests", 500)


if __name__ == "__main__":
    linear_test()
    root_test()
