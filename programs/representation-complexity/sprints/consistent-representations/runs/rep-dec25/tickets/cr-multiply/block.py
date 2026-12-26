"""Twelve-bit end-to-end arithmetic control. Run with Python 3.12 or later."""
from decimal import Decimal as C, getcontext
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

from filter import transform, parity
from product import quat, rule

N = 12
L = 2**N
M = 4
RHO = F(3, 4)
K = 3
R = 64*K**4
getcontext().prec = 80


def horizon(k):
    r = 64*k**4
    t = 1
    while 56*M*r*RHO**t > 1:
        t += 1
    return t, 20*r*t <= L*L


def mismatch_means():
    # For the fixed tiny instance take a complete mixing matrix. Every
    # coordinate after j transitions equals the j-th power of the mask mean.
    masks = transform(8, 3)
    return [F(sum(1-parity(i, mask) for mask in masks), len(masks))
            for i in range(256)]


def data(word):
    bit = lambda i: word >> i & 1
    digits, h = [], 0
    for j, (u, v) in enumerate(product(range(2), repeat=2)):
        a = bit(u)+bit(4+j)
        b = bit(2+v)+bit(8+j)
        digits.append(a-b)
        h |= (a ^ b) << (2*j)
    return digits, h


def filter_slacks(mu, h, t):
    z = mu**t
    # Union, variance and conditional contraction.
    assert h.bit_count() >= 1-mu
    assert t*(1-mu) >= 1-z and z*(1-z) >= 0
    if h:
        assert mu <= RHO
        step = (RHO-mu)*mu+RHO*(1-mu)
        assert step == RHO-mu**2
        loss = sum(RHO**(t-1-j)*mu**(2*j)*step for j in range(t))
        assert loss == RHO**t-z*z
    else:
        assert z == 1
    return z


def block(word, means, zs, t):
    d, h = data(word)
    mu, z = means[h], zs[h]
    v = [8**j*a for j, a in enumerate(d)]
    D = sum(v)
    x = L*D
    W = sum(b*b for b in v)
    W1 = sum(8**j*a*a for j, a in enumerate(d))
    cross = [8**(i+j)*(4*d[j]**2+2*d[i]*d[j]) for j in range(M) for i in range(j)]
    C0 = F(4, 7)*W1+sum(cross)
    assert min(cross) >= 0 and C0 == D**2-F(3, 7)*W
    assert W-D >= 0 and 2*W >= h.bit_count()
    A = ((2-4*x-z)**2+(1-4*x)**2*z*z)/2
    B = (1-z+2*x*z)**2+(2*x*z)**2
    G = 1+8*x*(x-1)
    assert G == A-B
    # Components of a list representing A-RB, grouped by how they arise.
    c = [1, 7*L*L*C0, (3*L*L-8*L)*W, 8*L*(W-D)]
    assert sum(c) == G-x*x
    c1 = [t*(2*W-h.bit_count()), t*(h.bit_count()-(1-mu)),
          t*(1-mu)-(1-z), z*(1-z), F(14, 3)*t*C0]
    assert sum(c1) == F(14, 3)*t*D**2-(1-z)**2
    c2 = [F(7, 3)*M*RHO**t*C0, M*W*(RHO**t-z*z),
          z*z*sum((v[i]-v[j])**2 for j in range(M) for i in range(j))]
    assert sum(c2) == F(7, 3)*M*RHO**t*D**2-D**2*z*z
    c += [2*(R-1)*a for a in c1]+[12*L*L*(R-1)*a for a in c2]
    c.extend([(R-1)*(1-z-2*x*z)**2,
              (1-(R-1)*(F(28*t, 3*L*L)+28*M*RHO**t))*x*x])
    assert min(c) >= 0 and sum(c) == A-R*B
    return G, x, z, c


def decimal(x):
    return C(x.numerator)/C(x.denominator)


def nodes():
    # For three factors, cosines are sqrt(3)/2, 0, -sqrt(3)/2.
    _, coeffs, _ = rule(K)
    for u in (C(3).sqrt()/2, C(0), -C(3).sqrt()/2):
        t = K*K*(1-u)
        d = sum(decimal(w)*t**j for j, w in enumerate(coeffs))/K
        yield t, d


def witness(blocks):
    # The exact tests above use rational energies. For this final
    # composition only, tabulate square roots of grouped losses and run
    # an 80-digit check of the actual real amplitude list.
    out = []
    for t, d in nodes():
        w = ((R+t)/(K*K)+d).sqrt()
        ordinary, special = [], []
        for _, x, z, c in blocks:
            z = decimal(z)
            a = ((2-4*x-z)/C(2).sqrt(), (1-4*x)*z/C(2).sqrt())
            b = (1-z+2*x*z, 2*x*z)
            ordinary.append(a+tuple(t.sqrt()*val for val in b))
            special.append([decimal(val).sqrt()/K for val in c]+[w*val for val in b])
        for j in range(K):
            for val in special[j]:
                v = (C(1), C(0), C(0), C(0))
                for i in range(K):
                    v = quat(v, (val, 0, 0, 0) if j == i else ordinary[i])
                out.extend(v)
    return out


def main():
    t, passed = horizon(K)
    assert passed
    assert not horizon(6)[1]
    means = mismatch_means()
    zs = [filter_slacks(mu, h, t) for h, mu in enumerate(means)]
    vals = [block(i, means, zs, t) for i in range(1 << N)]
    assert all(g > 0 for g, *_ in vals)
    print("block inputs", len(vals), "horizon", t, "long-list branch k=3, table branch k=6")
    rng = Random(3726)
    tests = [[vals[i], vals[j], vals[l]] for i, j, l in product((0, 1, 123, 4095), repeat=3)]
    tests += [[rng.choice(vals) for _ in range(K)] for _ in range(100)]
    worst = C(0)
    for case in tests:
        target = prod(row[0] for row in case)
        vec = witness(case)
        actual = sum(v*v for v in vec)
        worst = max(worst, abs(actual-target)/target)
    assert worst < C('1e-70')
    print("three-block inputs", len(tests), "outputs", len(vec), "worst relative", worst)


if __name__ == "__main__":
    main()
