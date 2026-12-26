"""Exact intervals for the forced-vertex comparison and finite probability checks."""
from fractions import Fraction as F
from math import comb
from itertools import combinations


def eneg(x):
    # Alternating Taylor remainders on the nonnegative line.
    assert 0 <= x <= 5
    z = F(1)
    y = z
    for j in range(1, 24):
        y *= -x/j
        z += y
    return z, z-y


def floorgrid(x):
    return F(int(x*10**8), 10**8)


def tau(d):
    # The extinction root lies between zero and 1/8 by the endpoint signs.
    lo, hi = F(0), F(1, 8)
    assert eneg(d*(1-hi))[1] < hi
    for _ in range(12):
        lo = floorgrid(eneg(d*(1-lo))[0])
        hi = floorgrid(eneg(d*(1-hi))[1])+F(1, 10**8)
    return lo, hi


def certificate():
    # d ranges from 2.5 through 5. tau decreases, while
    # P(d) = f(d)*exp(d/2) increases. No monotonicity of f is needed.
    assert eneg(F(5, 4))[0] > F(2, 7)
    assert eneg(F(20, 9))[1] < F(1, 9)
    assert 4*(F(3, 4)**5) < 1
    gaps = []
    for i in range(250, 500):
        a, b = F(i, 100), F(i+1, 100)
        tmin, tmax = tau(b)[0], tau(a)[1]
        emax = eneg(a/2)[1]
        emin = eneg(b/2)[0]
        fmin = 2*(1+a)*emin/(2+a+2*a*emax)
        omax = 1-a*tmin*eneg(2*b*tmax)[0]
        assert fmin < omax
        gaps.append(fmin*fmin - 2*tmax*(omax-fmin))
    assert min(gaps) > F(1, 400)
    return len(gaps), floorgrid(min(gaps))


def connection():
    # Recurrence by exposing the component of vertex 1.
    checks = 0
    for p in (F(1, 7), F(1, 3), F(2, 5), F(3, 4)):
        conn = [0, 1]
        for n in range(2, 16):
            prob = 1-sum(comb(n-1, j-1)*conn[j]*(1-p)**(j*(n-j)) for j in range(1, n))
            conn.append(prob)
            power = (1-(1-p)**(n-1))**(n-1)
            assert power/(n-1) <= prob <= power
            checks += 1
    return checks


def force(n):
    # Compare the exact new-vertex gain with its deterministic chord
    # precursor for all graphs through five vertices.
    pairs = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)]
    forbidden = [sum(1 << i for i, e in enumerate(pairs) if e & z == e)
                 for z in range(1 << n)]
    trials = 0
    for g in range(1 << len(pairs)):
        free = [z for z in range(1 << n) if not g & forbidden[z]]
        a = max(z.bit_count() for z in free)
        opt = [z for z in free if z.bit_count() == a]
        f = (1 << n)-1
        for z in opt:
            f &= z
        counts = [0]*(n+1)
        for nb in range(1 << n):
            if any(nb & z == 0 for z in opt):
                counts[nb.bit_count()] += 1
        for p in (F(1, 5), F(1, 2), F(4, 5)):
            gain = sum(v*p**i*(1-p)**(n-i) for i, v in enumerate(counts))
            b = (a-f.bit_count())*p/(1-p)
            assert gain >= (1-p)**a * (1+b/(1+b))
            trials += 1
    return trials


if __name__ == "__main__":
    print("intervals, certified minimum lower bound", certificate())
    print("connected probabilities", connection())
    print("new-vertex inequalities", sum(force(n) for n in range(1, 6)))
