"""Deterministic falsification checks for the steered comparison.

Run with assertions enabled and NumPy. Poisson sums use finite windows.
These are numerical diagnostics, independent of the Lean proofs.
"""

from itertools import product
from math import ceil, exp, floor, fsum, inf, isclose, lgamma, log, sqrt

import numpy as np


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=2e-12), (x, y)


def law(mu):
    if mu == 0:
        return np.array([1.0])
    limit = ceil(mu + 16 * sqrt(mu) + 64)
    weights = np.array([exp(y * log(mu) - mu - lgamma(y + 1))
                        for y in range(limit + 1)])
    close(fsum(weights), 1)
    return weights


def second(d, s):
    return 2*s*d + 2*d**2 + 2*(d**3 - d)/(3*s)


def raw_bit(k, y, m):
    # Direct enumeration of both signs and every potentially active radius.
    b = min(k, m)
    s = sqrt(k+1)
    end = max(k, y) + 3
    raw = s/(s+end)
    first = 0.0
    second_raw = 0.0
    for r in range(end):
        p = s/((s+r)*(s+r+1))
        raw += p
        for sign, h in [(1, b+r+1), (-1, b-r)]:
            if 1 <= h <= m and ((y >= h) == (sign > 0)):
                delta = sign*2/p
                first += p*delta/2
                second_raw += p*delta**2/2
    close(raw, 1)
    close(b+first, min(y, m))
    close(second_raw, second(abs(min(y, m)-b), s))
    return b+first


def pilot_grid(probs, ceiling):
    # Probability of each output of the auxiliary square-grid search.
    out = np.zeros(ceiling + 1)

    def visit(lo, hi, weight):
        if lo == hi:
            out[lo] += weight
            return
        mid = (lo + hi + 1)//2
        visit(lo, mid-1, weight * fsum(probs[:mid*mid]))
        visit(mid, hi, weight * fsum(probs[mid*mid:]))

    visit(0, ceiling, 1.0)
    close(fsum(out), 1)
    return out


def moments():
    for k, y, m in product(range(23), range(32), [1, 2, 4, 19, inf]):
        raw_bit(k, y, m)
    ratios = []
    for mu in [0, 1e-8, .001, .05, .7, 1, 3, 8, 16, 63, 100, 512, 1024]:
        p = law(mu)
        pg = pilot_grid(p, 32)
        y = np.arange(len(p), dtype=float)
        row = []
        for pilot, centers in [(p, y), (pg, np.arange(33, dtype=float)**2)]:
            ratio = 0.0
            for k, weight in zip(centers, pilot, strict=True):
                if weight == 0:
                    continue
                local = fsum(p * second(abs(y-k), sqrt(1+k))) - (mu-k)**2
                assert local >= -1e-11
                ratio += weight * local
            if mu:
                assert .999*mu <= ratio <= 120*mu
                row.append(ratio/mu)
            else:
                close(ratio, 0)
        if row:
            ratios.append(row)
    print("largest sampled variance/mean, Poisson and grid pilots",
          np.max(ratios, axis=0))


def reuse():
    # Overlap on the middle site. Use raw bit events with a deliberately
    # non-Poisson pilot table to challenge conditional centering.
    q = [.05, .4, .91]
    vecs = [(0, 0, 0), (1, 3, 0), (4, 0, 1), (2, 1, 2)]
    sums = []
    for x, y, z in vecs:
        row = []
        for k, mu in [(x+y, sum(q[:2])), (y+z, sum(q[1:]))]:
            for m in (inf, 2):
                answer = fsum(w * (raw_bit(k, t, m)+max(t-m, 0))
                              for t, w in enumerate(law(mu)))
                close(answer, mu)
                row.append(answer)
        sums.append(row)
    close(np.mean([r[0]*r[3] for r in sums]), sum(q[:2])*sum(q[1:]))
    # Simply reporting shared Poisson pilots instead gives covariance q[1].
    print("overlap cross moment matched, pilot-only covariance", q[1])

def overloaded():
    # All subsets of one named bin. By symmetry multiply by g, even if most
    # other bins are empty. Average over the second pilot Q as well.
    worst = 0.0
    skipped_bias = 0.0
    for means in [[.0001], [.02, .17, .53, .95], [1]*7]:
        mu = sum(means)
        for m in [1, 2, 3, 8, 24, 64, 128]:
            moments_by_size = np.zeros((len(means)+1, 2))
            for bits in product(range(2), repeat=len(means)):
                level = sum(b*q for b, q in zip(bits, means, strict=True))
                p = law(level)
                y = np.arange(len(p), dtype=float)
                residual = np.maximum(y-m, 0)
                close(fsum(p * np.minimum(y, m)) + fsum(p * residual), level)
                moments_by_size[sum(bits)] += [fsum(p * residual**2), fsum(p * residual)]
            total = bias = bill = 0
            for Q, prob in enumerate(law(mu)):
                g = 1+64*Q//m
                weights = np.array([g**(-j)*(1-1/g)**(len(means)-j)
                                    for j in range(len(means)+1)])
                second_raw, first = g * (weights[:, None]*moments_by_size).sum(axis=0)
                if mu/g > m/16:
                    assert m < 16*mu and Q < mu/4
                else:
                    assert second_raw <= 5*mu*exp(-11*m/16) + 1e-14
                total += prob*m*second_raw
                bias += prob*first
                bill += prob*(g+(g+mu)/m)
            worst = max(worst, total/mu)
            skipped_bias = max(skipped_bias, bias)
            assert bill <= 129*(1+mu/m)
    assert worst < 10 and skipped_bias > 0.01
    print("max tail charge/mean, largest bias if omitted", worst, skipped_bias)


def information():
    top = 0.0
    densities = []
    for z in np.geomspace(.001, 1024, 49):
        p = law(z)
        y = np.arange(len(p))
        for m in [1, 2, 5, 16, 128, 1024]:
            low = fsum(p[:m] * (y[:m]-z)**2)
            # E[(N-z) 1{N>=m}] = z Pr(N=m-1).
            prob = fsum(p[m:])
            numerator = low + (z*p[m-1])**2/prob if prob else low
            assert numerator <= z*(1+1e-10)
            top = max(top, numerator/min(m, z))
            if z > 2*m:
                assert numerator <= 256
            if m == 1:
                close(numerator, z*z*exp(-z)/(-np.expm1(-z)))
        h = np.arange(1, 33)**2
        lower = np.array([fsum(p[:i]) for i in h])
        upper = np.array([fsum(p[i:]) for i in h])
        close(fsum(lower+upper), len(h))
        densities.append((sum(p[i-1] for i in h if i <= len(p))*sqrt(1+z),
                          fsum(upper * lower)))
    assert top < 2
    assert min(d[0] for d in densities) > .25
    assert max(d[1] for d in densities) < 2
    print("max clipped information ratio", top)
    print("least scaled slope and max grid variance",
          min(d[0] for d in densities), max(d[1] for d in densities))


def prices():
    # Normalize all constant multipliers to one. Check the additive ceilings,
    # including d > T, and the actual floor at the allowed prefix price.
    worst = 0.0
    for n in [2**20, 2**26, 2**36, 2**44]:
        for d, t in product([10, 100, 10*(n//40960)],
                            [ceil(24*log(n)), int(sqrt(n)), n//3, n]):
            H, L, B = d*n*n/t, (d*n/t)**2, d*n**3/t**2
            for x, m in product([0, H/2, H, 2*H, sqrt(H*B), B/8, B],
                                [1, 2, 31, floor(n**.25), inf]):
                if x > B:
                    continue
                late = x < 2*H
                M = ceil(H/n) if late else floor(x/n)
                assert M >= d and (late or M*n <= x)
                U = 1+n/M
                W = n*U/t**2
                N = ceil(d*W*n/t)
                suffix = t*N*(d+t/(m*U)) + (n*M if late else 0)
                target = max(L, H*H/(H+x), H/m)
                worst = max(worst, suffix/target)
    assert worst < 10
    print("largest normalized cost ratio", worst)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    moments()
    reuse()
    overloaded()
    information()
    prices()
