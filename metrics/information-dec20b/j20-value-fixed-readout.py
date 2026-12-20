"""Exact shell checks for the fixed calibrated bit. Python 3.13, stdlib."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def centered(n):
    tests = 0
    for k in range(n + 1):
        p = F(k, n)
        m = []
        for r in range(n + 1):
            m.append(sum(choose(k, a) * choose(n-k, r-a)
                         * (1-p)**a * (-p)**(r-a)
                         for a in range(r+1)) / comb(n, r))
            if r >= 2:
                assert (n-r+1)*m[r] == -(r-1)*((1-2*p)*m[r-1] + p*(1-p)*m[r-2])
                tests += 1
    return tests


def read(n, devices):
    """All remaining positions are perfect. Exhaust the exceptional patterns."""
    m = len(devices)
    patterns = list(product(range(2), repeat=m))
    d = prod(1-a-b for a, b in devices)
    q = [((1-a, b), (a, 1-b)) for a, b in devices]
    h = [((1-b, -b), (-a, 1-a)) for a, b in devices]
    g = {}
    for y in patterns:
        g[y] = defaultdict(F)
        for u in patterns:
            g[y][sum(u)-sum(y)] += prod(H[i][j] for H, i, j in zip(h, u, y))/d
        assert sum(g[y].values()) == 1
        assert d*d*sum(map(abs, g[y].values())) <= 1
    rng = Random(8191+n)
    lam = [{j: F(rng.randrange(-128, 129), 128) for j in range(-m, m+1)}
           for _ in range(n+1)]
    f = {(t, y): d*d*sum(lam[t][j]*v for j, v in g[y].items())
         for t in range(n+1) for y in patterns}
    assert max(map(abs, f.values())) <= 1
    output = []
    for k in range(n+1):
        mass = defaultdict(F)
        for x in patterns:
            px = F(choose(n-m, k-sum(x)), comb(n, k))
            if px:
                for y in patterns:
                    t = k+sum(y)-sum(x)
                    mass[t, y] += px*prod(Q[j][i] for Q, i, j in zip(q, x, y))
        one = [defaultdict(F), defaultdict(F)]
        v = defaultdict(F)
        for (t, y), w in mass.items():
            for sign in range(2):
                one[sign][t] += w*(1+(2*sign-1)*f[t, y])/2
            for j, coeff in g[y].items():
                v[t, j] += coeff*w
        assert sum(map(lambda col: sum(col.values()), one)) == 1
        corrected = defaultdict(F)
        for (t, j), coeff in v.items():
            corrected[t+j] += coeff
        assert {i: u for i, u in corrected.items() if u} == {k: 1}
        for t in set(one[0]) | set(one[1]):
            assert one[1][t]-one[0][t] == d*d*sum(lam[t][j]*v[t, j] for j in lam[t])
        output.append(one)
    return output


def adverse(n):
    N = n+n//10
    rows = read(n, [(F(0), F(n, N))])
    z = sum(comb(N, k) for k in range(n+1))
    alt = [F((-1)**k*comb(N, k), z) for k in range(n+1)]
    totals = [sum(w*(q[0][t]+q[1][t]) for w, q in zip(alt, rows)) for t in range(n+1)]
    assert totals[:-1] == [0]*n and totals[-1] == alt[-1]*(1-F(n, N))
    def distance(drop):
        def law(s):
            norm = sum(alt[s::2])
            a = defaultdict(F)
            for k in range(s, n+1, 2):
                for b, block in enumerate(rows[k]):
                    for t, mass in block.items():
                        a[t if drop else (t,b)] += mass*alt[k]/norm
            return a
        p, q = law(0), law(1)
        return sum(abs(p[t]-q[t]) for t in set(p)|set(q))/2
    raw, bit = distance(True), distance(False)
    assert raw < bit and bit > F(1, 10000)
    print(n, "total TV, fixed-bit TV", float(raw), float(bit))


if __name__ == "__main__":
    print("centered identities", sum(centered(n) for n in range(2, 19)))
    mixed = [(F(0), F(9,10)), (F(7,8), F(1,16)), (F(2,7), F(4,7)),
             (F(1,2), F(1,2)-F(1,1024)), (F(1,4), F(1,4))]
    print("mixed shell columns", sum(len(read(n, mixed[:m])) for n in (5, 11, 27)
                                     for m in (2, 4, 5)))
    for size in (20, 40, 80, 160):
        adverse(size)
