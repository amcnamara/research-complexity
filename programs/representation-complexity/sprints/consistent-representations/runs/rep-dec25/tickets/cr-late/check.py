"""Finite diagnostics for cr-late. No external packages or data files."""

from decimal import Decimal as D, getcontext
from functools import cache
from itertools import product
from math import isqrt

getcontext().prec = 72


def response(t, p, gamma, eta):
    """Physical probability. Expand 4 asin(sqrt(p))^2 for small p."""
    if p == 0:
        return D(0)
    term = z = 4 * p
    for m in range(1, 50):
        term *= 4 * p * m**2 / ((2*m + 2) * (2*m + 1))
        z += term
    fast = (gamma + (gamma**2 - 4*z).sqrt()) / 2
    slow = z / fast
    survival = (fast * (-slow*t).exp() - slow * (-fast*t).exp()) / (fast - slow)
    return eta * (1 - survival) / 2


def ratios(h, x, gamma):
    def f(t):
        if x == 0:
            return (gamma*t - 1 + (-gamma*t).exp()) / gamma**2
        return response(t, x/h, gamma, D("0.5"))
    return f(2) / f(1), f(h) / (h*f(1))


def inverse_grid(n):
    # One-sided finite differences, including the removable value at zero.
    step = D("1e-16")
    dets = []
    for h, j, l in product((3, 4, 5, 31, 512, 1024, n), range(5), range(6)):
        gamma = 1 + D(j)/4
        x = min(D(1), h / D(n).sqrt()) * l / 5
        a, b = ratios(h, x, gamma)
        c, d = ratios(h, x + step, gamma)
        e, f = ratios(h, x, gamma + step)
        dets.append(((e-a)*(d-b) - (f-b)*(c-a)) / step**2)
    assert min(dets) > 0
    print("ratio Jacobians", len(dets), "minimum determinant", float(min(dets)))


def pooled(n):
    # A changed block in a population of two blocks. Every legal split of
    # each block into heavy/light counts, and every new pattern in block 1.
    scenarios = 0
    largest = D(0)
    splits = list(product(range(5), range(6)))
    for t, denominator in product((1, 3, n), (20, 8192, 2**30)):
        a = D(20)/(9*denominator*(n//10))
        u = t*a
        low = response(t, a*9/11, D("1.5"), D("0.75"))
        high = response(t, a*27/22, D("1.5"), D("0.5"))
        assert 0 < min(low, high) and abs(high-low) < 4*u*u

        @cache
        def law(k, heavy):
            probs = [D(1)]
            for i in range(k):
                p = high if i < heavy else low
                probs = [(1-p)*x+p*y for x, y in zip(probs+[0], [0]+probs)]
            return probs

        @cache
        def scaled(k, before, after):
            chi = sum((x-y)**2/y for x, y in zip(law(k, before), law(k, after)))
            return k*chi/u**3

        for (i, j), (l, m) in product(splits, repeat=2):
            k = i+j+l+m
            for r in range(max(0, i+j-5), min(4, i+j)+1):
                largest = max(largest, scaled(k, i+l, r+l),
                              scaled(18-k, 8-i-l, 8-r-l))
                scenarios += 1
    # A grid threshold only, not a proposed uniform constant.
    assert largest < 100
    print("physical two-pool comparisons", scenarios, "max scaled chi-square", float(largest))


def addresses():
    # Realize balanced physical cells. A unit is the mass of a selected site.
    n, g = 40967, 5
    cases = 0
    for inv in (20, 96):
        v = max(1, min(g*inv**2, n)//(4096*g))
        r = g*v
        u = (isqrt(n-1)+r)//r
        b = (n//(r*u)).bit_length()-1
        assert r*u >= isqrt(n-1)+1 and r*u*(1 << b) <= n
        for bit in range(b):
            side = [0]*n
            load = [0]*(2*g)
            for i, addr in product(range(r), range(1 << b)):
                cell = 2*(i//v) + (((addr >> bit) ^ i) & 1)
                start = ((i << b)+addr)*u
                side[start:start+u] = [cell]*u
                load[cell] += u
            k = (r << b)*u
            for c, count in enumerate(load):
                pad = n//(2*g) + (c < n % (2*g)) - count
                assert pad >= 0
                side[k:k+pad] = [c]*pad
                k += pad
            assert k == n and max(map(side.count, range(2*g))) == (n+2*g-1)//(2*g)
            for i in range(r):
                for addr in range(1 << b):
                    start = ((i << b)+addr)*u
                    chosen = side[start]
                    assert side[start:start+u] == [chosen]*u
                    for other in range(b):
                        off = ((i << b)+(addr ^ (1 << other)))*u
                        flipped = side[off]
                        assert chosen ^ flipped == int(other == bit)
                        # Divide the changed mass in units by the 1/(2r) scale.
                        lost = u - side[off:off+u].count(chosen)
                        assert 2*r*lost == 2*(r*u)*(other == bit)
                        cases += 1
    print("address flips", cases)


def screens():
    # Upper envelope of coherent bias before normalization divided by lambda.
    # Inside the active range allow error 2^-L. Outside, allow any weight
    # in [0, 64 a]. Use the exact binomial recurrence in decimal arithmetic.
    n = 2**20
    cap = D(1) / isqrt(n)
    worst = D(0)
    cases = 0
    for J, gamma, eta in product((6, 12, 20, 36), (D(1), D(2)), (D("0.5"), D("0.75"))):
        a0 = D(2)**(-J)
        sites = [(n//4, D(0)), (n//4, a0/n), (n//4, 2*a0/n), (isqrt(n)//2, cap)]
        count = n - sum(k for k, _ in sites)
        sites.append((count, (1-sum(k*p for k, p in sites))/count))
        bound = D(0)
        for k, p in sites:
            assert 0 <= p <= cap
            prob = response(1, p, gamma, eta)
            z = n*prob
            w = p/(D(1)/n+prob)
            left, error = D(1), D(0)
            for j in range(J, -1, -1):
                a = a0 * 2**j
                threshold = 16*(j+1)
                shots = threshold*n*2**(J-j)
                mass = failure = (1-prob)**shots
                for i in range(1, threshold):
                    mass *= (shots-i+1)*prob/(i*(1-prob))
                    failure += mass
                assert 0 <= failure <= 1+D("1e-55")
                failure = min(failure, D(1))
                active = z >= a/2 and (j == J or z <= 4*a)
                deviation = a / 2**((5*j+3)//4) if active else 64*a+w
                error += left*(1-failure)*deviation
                left *= failure
            bound += k*(D(1)/n+prob)*(error+left*w)
        worst = max(worst, bound/a0)
        cases += 1
    assert worst < 64
    print("coherent screen envelopes", cases, "max relative to bottom scale", float(worst))


if __name__ == "__main__":
    inverse_grid(2**20 + 17)
    pooled(2**20 + 17)
    addresses()
    screens()
