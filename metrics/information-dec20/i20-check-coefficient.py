"""Audit of shifted collision moments and adaptive fibre bounds.
Uses the independent rate review's integrator, never the COINS verifier.
Run with python3.13 -B. Assertions are required.
"""
from fractions import Fraction as Q
from itertools import product
from math import log2, prod
from pathlib import Path
from runpy import run_path

r = Q(1, 3)
b = r + Q(1, 10000)
sites = range(3)
masks = list(product((0, 1), repeat=3))


def moments():
    old = run_path(str(Path(__file__).with_name("i20-check-private.py")))
    data = old["load_rows"]()
    c = 2*b/(1-b)

    def integral(l, h, v, w, upper):
        # z_b=c*z_r on precisely this interval.
        mass, *rows = old["integrate"](l, h, v, w, upper)
        return [mass]+[mass-(mass-x)*c**k for k, x in enumerate(rows, 1)]

    tot = [Q(0)]*50
    assert len(set(k for k, *_ in data)) == len(data)
    assert sum(left+right for _, _, _, left, _, right in data) == 0
    excess = sum(Q(m, 200000000) for _, m, *_ in data)-1
    assert excess > 0
    for k, m, a, left, e, right in data:
        assert 80 <= k < 200 and m > 0 and min(a, e) >= 0
        assert min(left, right) >= 0 if k < 100 else max(left, right) <= 0
        row = integral(Q(k, 200), Q(k+1, 200), Q(a, 10**6), Q(e, 10**6), True)
        tot = [x+y for x, y in zip(tot, row)]
        for j, w in [(k, left), (k+1, right)]:
            u = Q(200, 3*j)
            B = Q(w, m)
            assert B < r/old["ln2_hi"]
            assert 3*B < 4*r*u/old["ln2_hi"]
            assert B > r*Q(old["lg"](200, 2*(3*j-200))+1, old["S"])
    base = integral(b, Q(1), Q(1), Q(1), False)
    gaps = [2*old["lambda_lo"]*y-x for x, y in zip(tot, base)]
    gaps.append(2*old["lambda_lo"]*(1-b-Q(1, 200))-tot[0])
    assert min(gaps) > 0
    print("strict endpoints", 2*len(data), "mass excess", excess)
    print("shifted minimum ppb floor", int(min(gaps)*10**9),
          "index (50 for tail)", gaps.index(min(gaps)))


def paths(prefix, probs, mass=Q(1), theta=()):
    i = len(prefix)
    if i == 3:
        yield prefix, mass, theta
        return
    p = probs[i][sum(x*2**j for j, x in enumerate(prefix))]
    if p < 1:
        yield from paths(prefix+(0,), probs, mass*(1-p),
                         theta+(max(Q(0), b-p)/(1-p),))
    if p > 0:
        yield from paths(prefix+(1,), probs, mass*p, theta+(min(b,p)/p,))


def fibres():
    tiny = Q(1, 10**18)
    laws = [
        [[r], [r-tiny, r+tiny], [r, r+tiny, r-tiny, r]],
        [[tiny], [r, 1-tiny], [1-tiny, b, r, tiny]],
        [[r], [Q(0), Q(1)], [b, tiny, Q(1), Q(0)]],
        [[Q(0)], [Q(0)]*2, [Q(0)]*4],
        [[Q(1)], [Q(1)]*2, [Q(1)]*4],
    ]
    count = null = signed = zeros = 0
    for probs in laws:
        rows = list(paths((), probs))
        for i, t in product(sites, [Q(2, 5), Q(1, 2), Q(99, 100), Q(1)]):
            avg = Q(0)
            for pattern in masks:
                if pattern[i]:
                    continue
                data = []
                for bits, mass, theta in rows:
                    h = [(1-u)*(1-t)/(1-b) for u in theta]
                    prob = mass*prod(h[j] if not pattern[j] else 1-h[j]
                                     for j in sites if j != i)
                    if prob:
                        label = (bits[i]+bits[(i+1)%3]+2*bits[(i+2)%3]) % 3
                        data.append((prob, bits[i], theta[i], label))
                total = sum(m for m, *_ in data)
                if not total:
                    continue
                assert total == t**sum(pattern)*(1-t)**(2-sum(pattern))
                p = sum(m*a for m, a, *_ in data)/total
                eta = p-r
                avg += total*eta
                null += not p
                V, W, D, O, O0, cov = ([Q(0)]*3 for _ in range(6))
                chi = var = Q(0)
                for m, bit, theta, j in data:
                    m /= total
                    v = (1-theta)/(1-b)
                    xi = 1-(1-r)*v-bit
                    y = bit/p if p else v
                    d = (t-r)*v+r*y
                    a = 1-(1-t)*v
                    assert a-d == xi+eta*y and d >= Q(1,15) and y <= 3*d
                    chi += m*(a-d)**2/d
                    var += m*xi**2
                    V[j] += m*v
                    W[j] += m*theta/b
                    D[j] += m*y
                    cov[j] += m*xi
                    O[j] += m*a/t
                    O0[j] += m*d/t
                assert chi <= 30*var+6*eta**2 and eta**2 <= var
                assert all(sum(u) == 1 for u in [V, W, D, O, O0])
                assert t*sum((x-y)**2/y for x,y in zip(O,O0) if y) <= chi
                for j in range(3):
                    if O0[j] == 0:
                        assert O[j] == 0
                        zeros += 1
                    L = (b*W[j]-(b-r)*V[j])/r
                    signed += L < 0
                    assert r*(L-D[j]) == eta*D[j]+cov[j]
                    assert t*O[j] == (t-r)*V[j]+r*L
                count += 1
            assert avg == sum(m*(a[i]-r) for a,m,_ in rows)
    assert min(null, signed, zeros) > 0
    print("conditional fibres", count, "null reveals", null,
          "negative entries", signed, "joint zeros", zeros)


def slope():
    def h(p):
        return -p*log2(p)-(1-p)*log2(1-p)
    # Composite mask and response entropy at the tight profile.
    def entropy(t, p):
        return h(t)-(1-p)*h((t-p)/(1-p))+t*h(p/t)+p if t < 1 else h(p)+p
    e = 2**-16
    for t in (0.4, 0.5, 0.685, 0.999, 1.):
        assert abs((entropy(t, 1/3+e)-entropy(t, 1/3-e))/(2*e)-2) < 1e-8
    print("central slope diagnostics passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    moments()
    fibres()
    slope()
