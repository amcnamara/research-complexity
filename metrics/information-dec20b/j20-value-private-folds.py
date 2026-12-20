"""Run with python3.13 -B. Exact finite identities and a floating point tilt."""
from fractions import Fraction as F
from itertools import product, combinations
from math import exp, prod


def inner(p, v):
    return sum(x*y for x, y in zip(p, v, strict=True))


def mixture(n):
    mu = [F(1, 9), F(1, 3), F(5, 9)]
    count = varied = 0
    for seed, t in product(range(3), [F(1, 5), F(1, 2), F(1)]):
        # Each observation is binary. Probabilities in [2/5,3/5].
        q = [F(8 + (i + seed) % 5, 20) for i in range(n)]
        p = [[(1-t)*q[i] + t*F(8 + ((x+1)*(i+2)+seed*x) % 5, 20)
              for i in range(n)] for x in range(3)]
        r = [inner(mu, column) for column in zip(*p, strict=True)]
        direct = tv = F(0)
        for word in product((0, 1), repeat=n):
            def mass(row):
                return prod(a if bit else 1-a for a, bit in zip(row, word))

            mix = inner(mu, map(mass, p))
            null = mass(r)
            direct += mix**2 / null
            tv += abs(mix - null)/2
            count += 1
        formula = wrong = F(0)
        for x, y in product(range(3), repeat=2):
            def gram(base):
                return prod(1+(p[x][i]-r[i])*(p[y][i]-r[i])/(b*(1-b))
                            for i, b in enumerate(base))

            formula += mu[x]*mu[y]*gram(r)
            wrong += mu[x]*mu[y]*gram(q)
        assert formula == direct and 4*tv**2 <= direct-1
        varied += wrong != direct
    return count, varied


def tilt():
    v = [-.8, -.4, .1, .7, .9, 1.]
    lam = 3.  # second derivative of log partition at most one
    lo, hi = -1., 1.
    for _ in range(80):
        h = (lo + hi)/2
        z = [exp(h*x) for x in v]
        mu = [a/sum(z) for a in z]
        m = inner(mu, v)
        if m < h*lam/2:
            hi = h
        else:
            lo = h
    assert abs(m-h*lam/2) < 1e-14 and max(mu) <= exp(4/lam)/len(mu)
    for j in range(-100, 101):
        w = j/10
        assert sum(a*exp(w*(x-m)) for a, x in zip(mu, v)) <= exp(lam*w*w/4)+1e-14
    return 201


def collision(n):
    beta = F(1, 8)
    count = 0
    for b in ((F(1), F(-1)), (F(0), F(0)), (F(1, 3), F(-2, 3))):
        mean = sum(a*a for a in b)/2
        outcomes = list(product(range(2), (-1, 1)))
        pairs = list(combinations(range(n), 2))
        total = avg = var = F(0)
        for word in product(outcomes, repeat=n):
            mass = prod((1+beta*z*b[j])/4 for j, z in word)
            raw = sum(2*word[i][1]*word[l][1] for i, l in pairs
                      if word[i][0] == word[l][0])
            estimate = raw/(len(pairs)*beta**2)
            total += mass
            avg += mass*estimate
            var += mass*(estimate-mean)**2
            count += 1
        assert total == 1 and avg == mean
        expected = (2/beta**4-mean**2 + 2*(n-2)*(mean/beta**2-mean**2))/len(pairs)
        assert var == expected
    return count


if __name__ == "__main__":
    counts = [mixture(n) for n in range(2, 8)]
    print("transcripts, altered by wrong denominator",
          sum(c for c, _ in counts), sum(v for _, v in counts))
    assert sum(v for _, v in counts) > 0
    print("numerical tilt directions", tilt())
    print("collision reports", sum(collision(n) for n in range(2, 6)))
