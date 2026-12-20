"""Exact weighted second moments for reusable directional calibration."""
from fractions import Fraction as F
from itertools import product

S = F(1, 2**24)  # D = 8


def variance(a, b):
    d = 1-a-b

    def var(u):
        z = u % S
        return z*(S-z)

    result = (1-a)**2*var(a/d) + a*a*var(b/d)
    assert 0 <= result <= 2*S*(a+b)
    return result


def check(rows, word):
    # Exact raw cross-moments of signed counts relative to the clean count.
    cov = {(0, 0): F(1)}
    total = 0
    for (a, b), x in zip(rows, word, strict=True):
        shift = 1-2*x
        v = variance(b, a) if x else variance(a, b)
        total += v
        out = cov.copy()
        for (i, j), mass in cov.items():
            for h, k in product(range(2), repeat=2):
                key = i+h*shift, j+k*shift
                out[key] = out.get(key, 0) + (-1)**(h+k)*mass*v
        cov = out
        assert sum(cov.values()) == 1
        cost = sum(4**abs(i)*m for (i, j), m in cov.items() if i == j)
        assert 1 <= cost and (1-9*total)*cost <= 1
        assert F(5, 3)*(cost-1) <= F(1, 128)**2


def controls():
    # Input chosen from the same advice. All inequalities use rational bounds.
    n, D = 2**31, 43
    s = F(1, 2**21*D)
    a = s/(2+s)
    assert a/(1-a) == s/2
    assert n*s < 42 and 64*D/s >= n
    assert n*a/4 > 1 and 4*F(1, n) < F(1, 3)
    # Noisy one with probability 2/3. Replacing its count by an
    # independent count gives a different correction in the kept range.
    joint = [F(0)]*3
    split = joint.copy()
    noisy = (F(1, 3), F(2, 3))
    for y, p in enumerate(noisy):
        for j, c in enumerate(((F(3, 2), F(-1, 2)), (1, 0))[y]):
            joint[y+j] += c*p
            for t, q in enumerate(noisy):
                split[t+j] += c*p*q
    assert joint == [F(1, 2), F(1, 2), 0]
    assert split == [F(7, 18), F(13, 18), F(-1, 9)]


if __name__ == "__main__":
    # First site nearly singular. The stress test does not need
    # the product determinant promise once the variance is bounded.
    lines = [(F(2, 3), F(1, 3)-F(1, 2**80)),
             (F(0), F(1, 11)), (F(1, 3), F(1, 9)),
             (S/3, S/5), (F(1, 7), F(6, 19)), (F(0), F(0))]
    for bits in product(range(2), repeat=len(lines)):
        check(lines, bits)
    controls()
    print("64 mixed words, 384 prefix covariance tests, two timing controls")
