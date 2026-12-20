"""Exact arithmetic checks for the finite list of count tests."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def exp2(i):
    return F(2)**i


def audit():
    # One state. Conditional on a prototype, take a pair of complementary
    # reports with probability one half each. The sample probability is 1/2.
    # The correction need not be centered at a fixed sample.
    tested = mixtures = 0
    for n in (4, 6, 8, 10):
        cap = n//2
        for k in range(n+1):
            z = [1]*k+[0]*(n-k)
            d = k-n//2
            probes = []
            # W below estimates C minus n/2 as in the proof.
            for s in product(range(2), repeat=n):
                w = 2*sum(a*b for a, b in zip(z, s))-n//2
                probes.append(w)
            assert sum(probes) == len(probes)*d
            assert sum((w-d)**2 for w in probes) == k*len(probes)
            for threshold in range(3):
                atoms = []
                for s, w in zip(product(range(2), repeat=n), probes):
                    # Second report is the complement. Its sampled count is
                    # generally not the complement of the first estimate.
                    other = 2*sum(s)-w-n
                    f = []
                    for value, estimate in ((d, w), (-d, other)):
                        e = estimate-value
                        g = max(-cap, min(cap, estimate)) if abs(estimate)>threshold else 0
                        assert abs(g) <= cap
                        res = value-g
                        assert abs(res) <= threshold+2*abs(e)+max(0, abs(value)-cap)
                        assert abs(res) <= abs(value)+abs(e)*(g != 0)
                        f.append(res)
                        tested += 1
                    atoms.append((exp2(f[0])+exp2(f[1]))/2)
                # Average conditional log <= log of the average. The effect
                # of conditional centering cancels after taking the average.
                avg = sum(atoms)/len(atoms)
                assert prod(atoms) <= avg**len(atoms)
                base = (exp2(d)+exp2(-d))/2
                assert avg <= exp2(cap)*base
                mixtures += 1
    return tested, mixtures


def prune():
    # Conditional signed coordinate moments at t=ln 2, n=64.
    # The pruning threshold in moment units is 2^16.
    rows = [(127, 4), (1, 32)]
    moments = [(p, (exp2(d)+exp2(-d))/2) for p, d in rows]
    bad = sum(p for p, a in moments if a > 2**16)
    assert bad == 1
    assert prod(a**p for p, a in moments) >= 2**(16*bad)
    assert all(a <= 2**16 for p, a in moments if p != bad)
    # All reserve corrections, including a reference count.
    count = 0
    for x, y, z in product(range(-6, 7), repeat=3):
        correction = (x, y, z, -x-y-z)
        reserve = [20-v for v in correction]
        assert min(reserve) >= 0 and sum(reserve) == 80
        count += 1
    return count


def annuli():
    # B fair. Counts n/2 and n/2 +- 4 sqrt(n). The rational tilt
    # exp(v) = 1+4/sqrt(n) tracks the shrinking violating interval.
    tests = 0
    for root in (16, 24, 32, 48, 64, 96, 128):
        n, d = root**2, 4*root
        p = F(1, 4096)
        assert 2*p*d*d == F(n, 128)
        assert comb(n, n//2-d) > 0
        b = 1+F(4, root)
        moment = 1-2*p+p*(b**d+b**(-d))
        target = ((1+b)**2/(4*b))**(n//2)
        assert moment > target**2
        if root >= 64:
            # The fixed tilt ln(2) already passes.
            assert 1-2*p+p*(exp2(d)+exp2(-d)) <= F(9, 8)**(n//2)
        tests += 1
    # Disjoint open intervals with distinct nonuniform scales.
    intervals = []
    upper = F(1, 2)
    for j in range(1, 20):
        lower = upper/F(2**j)
        intervals.append((lower, upper))
        upper = lower/2
    for a, b in intervals:
        for x in (a, b, (a+b)/2):
            hit = sum(u < x < v for u, v in intervals)
            assert hit <= 1
    # One fixed tilt detects triple matching (both parities give same score).
    assert 19**19 > 2**14*10**20
    assert (19**3+3*19) > 4*10**3
    return tests, len(intervals)


if __name__ == "__main__":
    print("Clipped estimators and conditional mixtures:", audit())
    print("Reserve tests:", prune())
    print("Moving direction checks and disjoint intervals:", annuli())
