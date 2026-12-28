"""Rational checks for balanced pairs, variable correlation and joint reads."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path
import runpy

ref = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                         "tickets/l2-synth-tolerance/limit.py"))


def rows():
    checked = 0
    for k in range(1, 5):
        for f in ref["monotone"](k):
            signs = ref["signs"](f, k)
            hist = [0]*(k+1)
            for u, v in product(range(1 << k), repeat=2):
                if signs[u] != signs[v]:
                    hist[(u ^ v).bit_count()] += 1
            for r in (Q(1, 2), Q(1, 5), Q(1, 8), Q(1, 64), Q(1, 1024)):
                w = (1-r)/2
                p = sum(c*w**j*(1-w)**(k-j) for j, c in enumerate(hist))/(1 << k)
                assert k*(1-2*p) >= r
                assert 4*p*(1-p) <= 1-r*r/(k*k)
                checked += 1
    return checked


def exact_type():
    cases = 0
    for n in range(8, 129, 4):
        for h in range((n+7)//8, n//4):
            # h pairs 01 and h pairs 10. All assignments with this histogram.
            t = (n//2-h, h, h, n//2-h)
            ways = comb(n, n//2)*comb(n//2, h)**2
            numerator = ways*prod(j**j for j in t)
            assert numerator*(n+1)**3 >= n**n
            assert 4*(4*(2*h)) < 8*n
            cases += 1
    return cases


def dependence():
    # Four independent pairs. Adjacent AND and OR rows share inputs cyclically.
    # Directly check the product inequality at four integral tilts.
    cases = 0
    for weights in ((3, 1, 1, 3), (5, 3, 3, 5), (9, 7, 7, 9)):
        for modes in product((0, 1), repeat=4):
            hist = [0]*5
            marg = [0]*4
            for z in product(range(4), repeat=4):
                mass = prod(weights[v] for v in z)
                count = 0
                for i, b in enumerate(modes):
                    a, c = z[i], z[i-1]
                    out = a | c if b else a & c
                    if out in (1, 2):
                        count += 1
                        marg[i] += mass
                hist[count] += mass
            den = sum(weights)**4
            assert sum(hist) == den
            for u in (2, 3, 5, 7):
                moment = sum(num*u**j for j, num in enumerate(hist))
                assert (den*moment)**2 <= prod(den+(u*u-1)*h for h in marg)
                cases += 1
    return cases


if __name__ == "__main__":
    print("monotone rows", rows(), "joint types", exact_type(), "read-two products", dependence())
