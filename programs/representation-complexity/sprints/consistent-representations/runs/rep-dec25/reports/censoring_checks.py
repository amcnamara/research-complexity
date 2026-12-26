"""Component checks for the censored Poisson comparison. Use assertions."""
from itertools import product
from math import comb
import mpmath as mp

mp.mp.dps = 85
R = mp.mpf


def close(x, y):
    assert abs(x - y) < R("1e-55") * max(1, abs(x), abs(y)), (x, y)


def atoms(a, h):
    """Return the probabilities of 0,...,h-1, then the aggregated upper tail."""
    p = [mp.exp(-a)]
    for i in range(1, h):
        p.append(p[-1] * a / i)
    p.append(mp.gammainc(h, 0, a, regularized=True))
    close(sum(p), 1)
    return p


def correction(a, h):
    p = atoms(a, h)
    mean = second = trigger = R(0)
    for c, prob in enumerate(p):
        base = c if c < h else 0
        use = int(c >= h-1)
        trigger += prob * use
        mean += prob * (base + use * a)
        second += prob * (base**2 + use * (2*base*a + a*a + a))
    close(mean, a)
    var = second - mean**2
    close(var, a * (1 + (h-1)*p[h-1]))
    return var, trigger * mp.exp(a)


def stopped():
    comparisons = 0
    worst = R(0)
    for h in (1, 2, 3, 5, 12, 64, 151):
        for a in map(R, ("1e-8", ".1", "1", "5", "11", "35", "64", "150", "600")):
            p = atoms(a, h)
            es = sum(i * w for i, w in enumerate(p))
            # Integrate the time before the h-th arrival in a unit exposure.
            et = sum(mp.gammainc(i+1, 0, a, regularized=True) for i in range(h)) / a
            close(es, a * et)
            correction(a, h)
            for ratio in map(R, (".1", ".75", ".999", "1.002", "2", "12")):
                b = a * ratio
                q = atoms(b, h)
                actual = sum(u * mp.log(u/v) for u, v in zip(p, q))
                rich = (a * mp.log(a/b) - a + b) * et
                cap = (a-b)**2/b * min(1, h/a)
                assert -R("1e-64") <= actual <= rich + R("1e-64") <= cap + R("2e-64")
                worst = max(worst, actual/cap)
                comparisons += 1
    print("directed KL comparisons", comparisons, "largest ratio", mp.nstr(worst, 8))


def independent_masks():
    c0 = mp.exp(mp.e) - 1
    seen = 0
    worst_cost = worst_ratio = R(0)
    for h in (1, 2, 4, 9, 18, 30, 100):
        for n in (1, 6, 12, 32, 100):
            for q in map(R, (".01", ".45", "1")):
                p = min(R(1), h/(2*c0*n*q))
                a = n*p*q
                cost = var = R(0)
                for j in range(n+1):
                    mass = comb(n, j)*p**j*(1-p)**(n-j)
                    v, c = correction(j*q, h)
                    cost += mass*c
                    var += mass*v
                assert cost <= mp.exp(1-h+c0*a)
                if h == 1:
                    close(var, a)
                else:
                    assert var <= a * (1 + (h-1)*mp.exp(mp.e-h+c0*a))
                worst_cost = max(worst_cost, cost)
                worst_ratio = max(worst_ratio, var/a)
                seen += 1
    for h in (1, 2, 7, 25):
        # Distinct site intensities, deterministic and random eligibility.
        qs = [R("0.004"), R(".015"), R(".1"), R(".9"), R(1)]
        ps = [R(1), R(".4"), R(".05"), R(".006"), R(".012")]
        a = sum(p*q for p, q in zip(ps, qs))
        assert a <= h/(2*c0)
        cost = var = R(0)
        for bits in product(range(2), repeat=len(qs)):
            w = mp.fprod(p if b else 1-p for p, b in zip(ps, bits))
            v, c = correction(sum(b*q for b, q in zip(bits, qs)), h)
            cost += w*c
            var += w*v
        assert cost <= mp.exp(1-h+c0*a)
        if h == 1:
            close(var, a)
        else:
            assert var <= a*(1+(h-1)*mp.exp(mp.e-h+c0*a))
        seen += 1
    # Common selector has the same mean but the fallback alone is expensive.
    h = 8
    n = h*h
    a = h/(2*c0)
    _, high = correction(R(n), h)
    assert high * a/n > mp.exp(50)
    print("independent masks", seen, "binomial maxima for extra shots and variance ratio",
          mp.nstr(worst_cost, 8), mp.nstr(worst_ratio, 8), "shared selector exceeds exp(50)")


def prices():
    cases = 0
    for power in (20, 36, 72):
        n = 2**power
        for d in (10, 10*(n//40960)):
            for t in (int(mp.ceil(24*mp.log(n))), 2**(power//2), n):
                H, L, B = R(d)*n*n/t, R(d*d)*n*n/(t*t), R(d)*n**3/(t*t)
                for x in (R(0), H, mp.sqrt(H*B), B):
                    for h in (1, 3, 2**(power//4), n):
                        m = max(H, x)/n
                        u = max(1+n/m, R(t)/(d*h))
                        y = max(L, H*H/(H+x), H/h)
                        # L*u <= L + 2*y and d*t <= d*n = H**2/B <= 2*y.
                        # At t=n, x=B the sum can exceed 4*y.
                        assert y <= L*u + d*t <= 5*y
                        cases += 1
    print("unrounded schedule comparisons", cases)


if __name__ == "__main__":
    stopped()
    independent_masks()
    prices()
