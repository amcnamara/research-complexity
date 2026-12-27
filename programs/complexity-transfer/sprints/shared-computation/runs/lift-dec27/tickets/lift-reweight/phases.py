"""Exact checks for the simultaneous pattern estimates in threshold.md.

The toy scaling and thresholds differ from the asymptotic constants.
All probability and trigonometric arithmetic in this file is rational.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

from finite import ch


def rotation(total, c, s):
    a, b = F(1), F(0)
    for _ in range(abs(total)):
        a, b = a*c-b*s, a*s+b*c
    return a, b if total >= 0 else -b


def factors(x, sites, trig):
    c, s = rotation(sum(ch(x, 1 << i) for i in sites), *trig)
    f = [1+F(3, 4)*z for z in (s, c, -s, -c)]
    # A quadratic upper approximation to sqrt(f) for this test on [1/4, 7/4].
    v = [(1+y)/2-(y-1)**2/12 for y in f]
    h = [F(65, 64)*y for y in v]
    assert all(0 < b <= 2 and b*b >= a*F(65, 64)**2 for a, b in zip(f, h))
    assert sum(f)/4 == 1 and sum(h)/4 == F(8125, 8192)
    return f, h


def phase_lists():
    # One phase on the parent, two phases on the children. Every pattern
    # is checked, including prescriptions with zero free positions.
    words = range(16)
    blocks = [(0, 1, 2, 3), (0, 1), (2, 3)]
    trig = [(F(4, 5), F(3, 5)), (F(3, 5), F(4, 5)), (F(3, 5), F(4, 5))]
    values = [[factors(x, sites, rotation_pair)
               for sites, rotation_pair in zip(blocks, trig)] for x in words]
    lists = list(product(range(4), repeat=3))
    columns = []
    for p, q, r in lists:
        row = []
        for x in words:
            a, b, c = values[x]
            old, new = a[0][p], b[0][q]*c[0][r]
            normal = old*new
            bad_old = a[1][p]*new
            bad_first = old*b[1][q]*c[0][r]
            bad_full = old*b[1][q]*c[1][r]
            miss = min(old, b[0][q]) < F(65, 64)**2 or new < F(65, 64)**4
            row.append([normal, bad_old, bad_first, bad_full, normal*int(miss)])
        columns.append(row)
    checks = fixed = 0
    for pattern in product((-1, 0, 1), repeat=4):
        cells = [x for x in words if all(z in (0, ch(x, 1 << i))
                                         for i, z in enumerate(pattern))]
        mixtures = []
        for row in columns:
            normal, old, first, full, lost = [sum(entry)/len(cells)
                                             for entry in zip(*(row[x] for x in cells))]
            assert 0 <= lost <= min(normal, old+first+full)
            mixtures.append([normal, old, first, full])
            checks += 1
        mean = F(8125, 8192)
        assert [sum(y)/len(lists) for y in zip(*mixtures)] == [1, mean, mean, mean**2]
        fixed += int(len(cells) == 1)
    print(checks, "list-pattern pairs,", fixed, "fully prescribed words,",
          "replacement mean", mean)


def projected_bound():
    # A nonuniform input. Compare the averaged projected Parseval identity
    # and the absolute error bound before relaxing the inclusion probability.
    n, k, d = 7, 4, 2
    words = range(1 << n)
    sites = [sum(1 << i for i in p) for p in combinations(range(n), k)]
    a = [(19*x ^ (x >> 2)) % 23+1 for x in words]
    mu = [F(z, sum(a)) for z in a]
    moments = [sum(p*ch(x, s) for x, p in enumerate(mu)) for s in words]
    variance = F(0)
    for m in sites:
        mass = {s: F(0) for s in words if s & ~m == 0}
        for x, p in enumerate(mu):
            mass[x & m] += p
        var = sum(((1 << k)*p-1)**2 for p in mass.values())/(1 << k)
        assert var == sum(moments[s]**2 for s in mass if s)
        variance += var/len(sites)
    assert variance == sum(moments[s]**2 * F(comb(k, s.bit_count()), comb(n, s.bit_count()))
                           for s in words if s and s.bit_count() <= k)
    for trial in range(8):
        coeff = {s: (s*13+trial*17) % 19-9 for s in words if s.bit_count() <= d}
        vals = [sum(v*ch(x, s) for s, v in coeff.items()) for x in words]
        uniform = F(sum(v**2 for v in vals), len(vals))
        err = sum(p*v*v for p, v in zip(mu, vals))-uniform
        assert F(sum(v**4 for v in vals), len(vals)) <= 9**d * uniform**2
        assert err**2 * F(comb(k, 2*d), comb(n, 2*d)) <= variance * 9**d * uniform**2
    print(len(sites), "projected variances and 8 fourth moment checks")


if __name__ == "__main__":
    phase_lists()
    projected_bound()
