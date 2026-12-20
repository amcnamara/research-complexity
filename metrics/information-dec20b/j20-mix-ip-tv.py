"""Exact controls for IP interpolation and finite numerical discrepancy tests."""

from fractions import Fraction
from math import comb, exp, log, log1p, sqrt
from random import Random


def negbin(a, j):
    if j == 0:
        return 1
    return (-1)**j * comb(a+j-1, j)


def odd_coeff(a, d):
    # H(t)=sum c_j binom(t,j) from signed forward differences.
    c = [a % 2] + [0]*d
    for i in range(1, d+1):
        for j in range(i+1):
            c[j] -= (-1)**a * ((-2)**i//2) * negbin(a, i-j)
    return c


def at(c, t):
    return sum(z*comb(t, j) for j, z in enumerate(c))


def exact():
    windows = scores = 0
    for n in range(1, 18):
        for a in range(n+1):
            for d in range(n-a+1):
                c = odd_coeff(a, d)
                cap = (d+1)*2**d*comb(3*n, d)
                assert sum(abs(z)*comb(n, j) for j, z in enumerate(c)) <= cap
                assert all(at(c, t) == t % 2 for t in range(a, a+d+1))
                windows += 1
                if n > 7:
                    continue
                # Expand literal local factors, including coincident variables.
                terms = [(s, c[s.bit_count()]) for s in range(1 << n)
                         if s.bit_count() <= d]
                h = [0]*(1 << n)
                for s, u in terms:
                    for t, v in terms:
                        h[s | t] -= u*v
                assert sum(map(abs, h)) <= cap**2
                for z in range(1 << n):
                    assert sum(v for s, v in enumerate(h) if s & z == s) == -at(
                        c, z.bit_count())**2
                    scores += 1
    return windows, scores


def generator():
    for n in range(1, 8):
        for x in range(1 << n):
            for y in range(1 << n):
                p, s = Fraction(1), 1
                for i in range(n):
                    r = n-i
                    h = 2 + Fraction(s, 2**r)
                    if (x & y) >> i & 1:
                        s *= -1
                    p *= (2 + Fraction(s, 2**(r-1))) / (4*h)
                assert p == Fraction(2+s, (4**n)*(2+Fraction(1, 2**n)))


def tilted_profiles():
    # An unsquared interpolation can put huge positive log mass on a tail.
    bad = 0
    limit = 0.75*log(1.5) + 0.25*log(.5)
    for n in (64, 96, 160, 256, 512):
        a = n//4 - int(1.6*sqrt(n))
        d = 2*(n//4-a)
        c = odd_coeff(a, d)
        raw = [at(c, t) for t in range(n+1)]
        base = [Fraction(comb(n, t)*3**(n-t), 4**n) for t in range(n+1)]
        tails = sum(w for j, w in enumerate(base) if j < a or j > a+d)
        bad += min(raw) < -2*n
        # Normalize via exponents with exact integers before floating conversion.
        p = [float(w)/(3**(t % 2)) for t, w in enumerate(base)]
        q = [float(w)*exp(-log(3)*v*v) for w, v in zip(base, raw)]
        A, B = sum(p), sum(q)
        tv = sum(abs(u/A-v/B) for u, v in zip(p, q))/2
        rev = sum(v/B*log(v*A/(u*B)) for u, v in zip(p, q) if v)
        fwd = sum(u/A*(log(B/A) + log(3)*(h*h - t % 2))
                  for t, (h, u) in enumerate(zip(raw, p)))
        assert tv <= 2*float(tails) + 1e-14
        assert rev <= 6*float(tails) + 1e-14
        assert fwd > limit and tv < 1/32
    return bad


def trial():
    rng = Random(643218)
    cases = 0
    for n in range(1, 7):
        N = 1 << n
        # Denominator for visible density relative to uniform.
        p = [[(2+(-1)**((x & y).bit_count()))/(2+1/N) for y in range(N)]
             for x in range(N)]
        r = [sum(row)/N for row in p]
        mutual = sum(p[x][y]*log(p[x][y]/(r[x]*r[y]))
                     for x in range(N) for y in range(N))/N**2
        for bias in (-1e4, -4, 0, 3, 1e4):
            for _ in range(6):
                def side():
                    w = [rng.uniform(-2, 2) for _ in range(n)]
                    return [sum(t for j, t in enumerate(w) if x >> j & 1)
                            for x in range(N)]
                a, b, g, h = side(), side(), side(), side()
                scores = []
                gain = 0.
                for x in range(N):
                    for y in range(N):
                        t = bias+a[x]+b[y]
                        u = max(t, 0)+log1p(exp(-abs(t)))
                        gain += (p[x][y]-r[x]*r[y])*u / N**2
                        scores.append((g[x]+h[y]+u, p[x][y]))
                assert abs(gain) <= 4*n/sqrt(N)+1e-8
                mx = max(s for s, _ in scores)
                Z = mx + log(sum(exp(s-mx) for s, _ in scores)/N**2)
                kl = sum(u*(log(u)+Z-s) for s, u in scores)/N**2
                assert kl + gain + 1e-8 >= mutual
                cases += 1
    return cases


if __name__ == "__main__":
    print("intervals, expanded squares", exact())
    generator()
    print("pair words", sum(4**n for n in range(1, 8)))
    print("unsquared failures", tilted_profiles(), "of 5")
    print("softplus tests", trial())
