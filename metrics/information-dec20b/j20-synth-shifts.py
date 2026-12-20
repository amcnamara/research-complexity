"""Exact rational tests for a hidden shift of one heterogeneous BSC vector."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def elementary(ds):
    e = [F(1)]
    for d in ds:
        e = [s+d*t for s, t in zip(e+[0], [0]+e)]
    return e


def multipliers(ds):
    return [x/comb(len(ds), i) for i, x in enumerate(elementary(ds))]


def centered(ds, z):
    n = len(ds)
    c = [F(1), F(0)]
    for j in range(1, n):
        c.append(-F(j, n-j)*((1-2*z)*c[j]+z*(1-z)*c[j-1]))
    den = [1-(1-d)*z for d in ds]
    b = [(1-d)/u for d, u in zip(ds, den)]
    return prod(den)*sum((-1)**j*x*c[j] for j, x in enumerate(elementary(b)))


def kraw(n):
    return [[sum((-1)**b*comb(i, b)*comb(n-i, j-b)
                 for b in range(j+1)) for i in range(n+1)] for j in range(n+1)]


def apply(a, x):
    return [sum(s*t for s, t in zip(row, x, strict=True)) for row in a]


def transform(k, mult, p):
    q = apply(k, p)
    return apply(k, [x*t/2**(len(p)-1) for x, t in zip(q, mult)])


def exact(ds):
    n = len(ds)
    mult = multipliers(ds)
    assert mult[-1] == prod(ds)
    for i, x in enumerate(mult):
        assert centered(ds, F(i, n)) == x
    for z in (F(-1, 2), F(2*n-1, 2*n)):
        # Direct expansion on raw inclusion moments.
        val = F(1)
        raw = F(1)
        for j, e in enumerate(elementary([1-d for d in ds])[1:]):
            raw *= -(n*z-j)/(n-j)
            val += e*raw
        assert centered(ds, z) == val
    k = kraw(n)
    norms = []
    for i in range(n+1):
        point = [int(j == i) for j in range(n+1)]
        col = transform(k, [1/x for x in mult], point)
        assert transform(k, mult, col) == point
        norms.append(sum(map(abs, col)))
    assert max(norms) == norms[0] >= 1/prod(ds)
    return norms[0]


def shifted(ds):
    n = len(ds)
    k = kraw(n)
    mult = multipliers(ds)
    vectors = list(product(range(2), repeat=n))
    laws = [{w: F(0) for w in vectors} for _ in range(n+1)]
    for x in vectors:
        i = sum(x)
        for noise in vectors:
            y = tuple(a ^ b for a, b in zip(x, noise))
            p = prod((1+(-1)**b*d)/2 for d, b in zip(ds, noise))/comb(n, i)
            for s in range(n):
                laws[i][y[s:]+y[:s]] += p/n
    for i, law in enumerate(laws):
        p = [sum(v for w, v in law.items() if sum(w) == j) for j in range(n+1)]
        assert p == transform(k, mult, [int(i == j) for j in range(n+1)])
    tv = sum(abs(sum((-1)**i*comb(n, i)*law[y] for i, law in enumerate(laws)))
             for y in vectors)/2**n
    assert tv == prod(ds)
    return laws


if __name__ == '__main__':
    devices = [F(1), F(1), F(1, 2), F(1, 2)]
    laws = shifted(devices)
    adj, opp = (1, 1, 0, 0), (1, 0, 1, 0)
    assert laws[0][adj] and not laws[0][opp] and laws[2][opp]
    for ds in product([F(1), F(1, 3), F(1, 9)], repeat=4):
        shifted(ds)
        exact(ds)
    print("82 cyclic experiments, 81 count inversions")
    for n in (8, 16, 32):
        for name, ds in (
                ("homogeneous", [F(3, 4)]*n),
                ("uneven", [F(1, n**4), F(1, n)] + [F(n-1, n)]*(n-2)),
                ("one weak", [F(1, n**7)]+[F(1)]*(n-1))):
            norm = exact(ds)
            if name == "homogeneous":
                assert norm*prod(ds) == 1
            print(n, name, "norm = %.8g, norm times product = %.8g" %
                  (norm, norm*prod(ds)))
    ds = [F(1)]*6+[F(1, 2)]*2
    kernel = transform(kraw(8), [1/x for x in multipliers(ds)], [1]+[0]*8)
    assert kernel[8] == -F(13077, 38537477888)
    assert exact(ds) == 4-2*kernel[8]
    print("strict excess over reciprocal product =", -2*kernel[8])
