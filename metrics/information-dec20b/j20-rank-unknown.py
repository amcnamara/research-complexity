"""Finite rational tests of the conditional model and its boundary cases."""
from fractions import Fraction as F
from itertools import product
from math import prod


def signs(n):
    return tuple(product((-1, 1), repeat=n))


def reset_check(n):
    theta = F(1, 100*n)
    words = signs(n)
    tuples = 0
    for mask in range(1 << (n-1)):
        den = (2*theta.denominator)**n
        total = second = 0
        means = [0]*(n-1)
        for w in words:
            c = weight = 1
            for i, x in enumerate(w):
                weight *= theta.denominator + x*c
                if mask >> i & 1:
                    c *= x
            total += weight
            second += weight**2
            means[0] += weight*w[1]
            for j in range(1, n-1):
                means[j] += weight*w[j-1]*w[j]*w[j+1]
        assert total == den and F(second*2**n, den**2) == (1+theta**2)**n
        assert F(means[0], den) == (theta**2 if mask & 1 else theta)
        for j in range(1, n-1):
            val = F(means[j], den)
            if mask >> j & 1:
                assert val >= theta**2
            else:
                assert val <= theta**3
            tuples += 1
    return tuples


def segment_test(n):
    # Edge rule may depend on the entire observed local prefix, even for
    # one-bit segments. A full path is a product of these probabilities.
    words = signs(n)
    paths = [[] for _ in range(n+1)]
    paths[0] = [()]
    probs = {}
    for j in range(1, n+1):
        for i, f in product(range(j), (0, 1)):
            if i == 0 and f:
                continue
            edge = i, j, f
            for v in paths[i]:
                paths[j].append(v+(edge,))
            for x in words:
                h = prod(x[:i]) if f else 1
                numerator = 5+h*prod(x[i:j])*(1+(j-i)%3)
                probs[edge, x] = F(numerator, 5*2**(j-i))
    values = []
    for v in paths[n]:
        w = {x: prod(probs[e, x] for e in v) for x in words}
        assert sum(w.values()) == 1
        values.append(w)
    for x, y in product(words, repeat=2):
        dp = [F(1)]
        for j in range(1, n+1):
            dp.append(max(dp[i]*probs[(i, j, f), x]*probs[(i, j, f), y]
                          for i, f in product(range(j), (0, 1)) if i or not f))
        assert dp[-1] == max(w[x]*w[y] for w in values)
    return len(values), len(words)**2


def plug_test():
    cnt = 0
    for n, d, weight in product((2, 4, 16, 1200), (F(0), F(1, 7)), (F(0), F(1, 2))):
        eta = F(1, 2**n)
        for orientation in (F(0), F(1, 4), F(1, 2), F(1)):
            means = []
            for before in (False, True):
                z = F(0)
                for a, b in ((0, 0), (0, 1), (1, 0)):
                    p = d if a or b else 1-2*d
                    for toggle, r in ((0, 1-orientation), (1, orientation)):
                        orig, sib = (0, eta if before else 0)
                        if b ^ toggle:
                            orig, sib = sib, orig
                        z += p*r*(orig+sib)/2
                means.append((1-weight)*z+weight*F(1, 5))
            assert means[1]-means[0] == (1-weight)*eta/2 >= eta/4
            cnt += 1
    return cnt


if __name__ == "__main__":
    print("running-sign triple checks", sum(reset_check(n) for n in range(2, 10)))
    print("path laws, two-record optimizers", segment_test(4))
    print("substitution gaps", plug_test())
