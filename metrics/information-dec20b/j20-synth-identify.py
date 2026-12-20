"""Integer and rational controls for the single-projection experiments."""
from fractions import Fraction as F
from itertools import product
from math import comb


def kraw(n, r, j):
    # r is the number of negative factors A_i X_i.
    return sum((-1)**i * comb(r, i) * comb(n-r, j-i) for i in range(j+1))


def sign(word, subset):
    return (-1)**((word & subset).bit_count())


def projected(n):
    checks = 0
    for j in range(min(4, n)+1):
        table = [kraw(n, r, j) for r in range(n+1)]
        for x in range(2**n):
            vals = [table[(x ^ a).bit_count()] for a in range(2**n)]
            assert sum(v*v for v in vals) == 2**n * comb(n, j)
            for s in range(2**n):
                if s.bit_count() == j:
                    assert sum(v * sign(a, s) for a, v in enumerate(vals)) == 2**n * sign(x, s)
                    checks += 1
    return checks


def law(n, masses, coeff):
    # Natural coefficients are ln(2) times the supplied integers.
    weights = [F(2)**sum(c*sign(x, s) for s, c in coeff.items()) for x in range(2**n)]
    z = [sum(w for x, w in enumerate(weights) if x.bit_count() == r)
         for r in range(n+1)]
    return [w*masses[x.bit_count()]/z[x.bit_count()] for x, w in enumerate(weights)]


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q))/2


def stability():
    n = 6
    mu = [F(0), F(1, 4), F(0), F(1, 2), F(1, 4), F(0), F(0)]
    checked = 0
    for h in (F(0), F(1, 8), F(1, 2**80)):
        nu = mu[:]
        nu[2], nu[3] = h, mu[3]-h
        for a, b in product(range(-2, 3), repeat=2):
            p = law(n, mu, {15: a, 18: 1})
            q = law(n, nu, {15: b, 18: 1})
            residual = max(abs(sum((u-v)*sign(x, s) for x, (u, v) in enumerate(zip(p, q))))
                           for s in [15, 18])
            # Only changed coordinates matter in the paired KL bound.
            assert 4*max(0, tv(p, q)-h)**2 <= abs(a-b)*(residual+2*h)
            checked += 1
    return checked


def alternating(d, m):
    n = d*m
    mask = 2**d - 1
    def count(x):
        return sum(((x >> (d*i)) & mask) == mask for i in range(m))
    words = [(x, count(x)) for x in range(2**n)]
    # Tilt alpha=1/2. Compare pushed forward TV exactly.
    total = sum(2 + (-1)**k for x, k in words)
    gap = [F(2+(-1)**k, total) - F(1, 2**n) for x, k in words]
    full = sum(map(abs, gap))/2
    seen = {}
    for (_, k), v in zip(words, gap):
        seen[k] = seen.get(k, 0) + v
    assert sum(map(abs, seen.values())) == 2*full
    worst = F(0)
    for a in range(2**n):
        seen = {}
        for (x, _), v in zip(words, gap):
            label = x.bit_count(), (x^a).bit_count()
            seen[label] = seen.get(label, 0) + v
        worst = max(worst, sum(map(abs, seen.values()))/2)
    assert 0 < worst < full
    return full, worst


def oracle():
    tests = 0
    for d, m in ((2, 5), (3, 4), (4, 3)):
        mask = 2**d - 1
        mu = F(d*(2**(d-1)-1), mask)
        sums = [[0, 0] for _ in range(m+1)]
        nn = [0]*(m+1)
        for x in range(2**(d*m)):
            k = sum(((x >> (d*i)) & mask) == mask for i in range(m))
            nn[k] += 1
            h = k*d + (m-k-2)*mu + d-1 - x.bit_count()
            for b, j in enumerate((1, d)):
                if x & (1 + 2**j) == 0:
                    sums[k][b] += h
        for k in range(m+1):
            assert sums[k][1] == 0
            assert sums[k][0]/F(nn[k]) == F(m-k, m)*F(2**(d-2), mask)*(F(d, 2)-mu)
            tests += 1
    return tests


if __name__ == "__main__":
    print("oracle pair slices", oracle())
    print("scan moments", sum(projected(n) for n in range(1, 9)))
    print("zero or rare slice checks", stability())
    for d, m in ((2, 4), (3, 3)):
        print("d, m", d, m, "TV oracle, worst signs", alternating(d, m))
