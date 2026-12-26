"""Independent exact-arithmetic controls for rounding, penalty and sharing."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor, prod


WORDS = ((0, 0), (0, 1), (1, 0), (1, 1))
TRIPLES = tuple(product(WORDS, repeat=3))
BASE = ((1, 2, 7), (3, 4, 5), (1, 6, 7))


def rows(x):
    # h(a,b)=a AND b. Use a as its redundant guard, with identical
    # frozen answers h. A fourth row is the exact positive OR.
    f = int(any(map(all, x)))
    score = 2*sum(a for a, _ in x) + f
    v = [(int(score >= j), int(l <= score < j or score >= t)) for l, j, t in BASE]
    return f, v + [(0, f)]


def tally(counts):
    err, cuts = 0, {}
    for x in TRIPLES:
        f, v = rows(x)
        err = max(err, sum(c*(y != f) for c, (_, y) in zip(counts, v)))
        g = sum(c*u for c, (u, _) in zip(counts, v))
        w = sum(c*((u | y) + (u & y)) for c, (u, y) in zip(counts, v))
        cuts[x] = (g, w)
    n = sum(counts)
    if 3*err >= n:
        return False
    point = [(0, 0)]*3
    for i in range(3):
        last = cuts[tuple(point)][0]
        threshold = last+n-err
        wrong = []
        for word in WORDS:
            point[i] = word
            g, w = cuts[tuple(point)]
            assert g >= last
            if (w >= threshold) != all(word):
                assert not all(word) and g-last >= n-2*err
                wrong.append(word)
        if not wrong:
            return True
        point[i] = wrong[0]
    raise AssertionError("three failed block restrictions")


def rounding():
    cases = certified = trials = fails = 0
    d = 3
    for alpha in (F(1, 4), F(2, 13), F(1, 97), F(1, 2**47 + 1)):
        p = [(1-alpha)/3]*3 + [alpha]
        costs = [17, 29, 53, alpha.denominator]
        u = sum(w*c for w, c in zip(p, costs))
        eps = alpha/3
        for n in [*range(1, 16), ceil((16*d+4*4)/eps), ceil(16*d/eps**2)]:
            options = []
            var = 0
            for w in p:
                lo = floor(n*w)
                a = n*w-lo
                var += a*(1-a)
                options.append([(lo, 1-a), (lo+1, a)])
            assert var <= min(1, n)
            safe = n*eps >= 8*d and (n*eps)**2 >= 8*d*var
            total = charge = expected_n = sq = bad = 0
            for items in product(*options):
                c, w = zip(*items)
                prob = prod(w)
                if not prob:
                    continue
                bill = sum(v*(1+x) for x, v in zip(costs, c))
                total += prob
                expected_n += prob*sum(c)
                sq += prob*(sum(c)-n)**2
                charge += prob*bill
                good = tally(c)
                trials += 1
                fails += int(not good)
                if not good or bill > 4*n*(u+1) or sum(c) > 4*n:
                    bad += prob
            assert (total, expected_n, sq, charge) == (1, n, var, n*(u+1))
            if safe:
                certified += 1
                assert bad < F(3, 4)
            cases += 1
    assert certified >= 8 and fails > 0
    print("scales", cases, "certified", certified, "rounded lists", trials,
          "failures below certificate", fails)


def penalty():
    cases = 0
    for p, q in ((2, 1), (3, 2), (17, 16)):
        for f, b, z in product(range(8), repeat=3):
            if f*q <= b*p:
                continue
            step = q*q*f + p*p*b + p*q*z
            assert step == p*q*(f+b+z) - (p-q)*(q*f-p*b)
            paths = {0: 1}
            for n in range(12):
                bad = sum(w for x, w in paths.items() if x <= 0)
                assert bad * (p*q)**n <= step**n
                nxt = {}
                for x, w in paths.items():
                    for diff, t in ((1, f), (-1, b), (0, z)):
                        nxt[x+diff] = nxt.get(x+diff, 0) + w*t
                paths = nxt
                cases += 1
    print("penalized pair path bounds", cases)


def count():
    # Exact integer upper bound on log2(description count) with all
    # index choices included. Check the ratio for three subset sizes.
    checks = 0
    for k in (32, 64, 128, 256):
        for ell in (k//2, k, 2*k):
            t, b = 2**(2*k), 2**ell
            for selected in (1, t//(2**28*k)+1, t):
                g = selected*b//(200*(2*k+ell))
                w = (2*ell+g+1).bit_length()
                log = g.bit_length() + (4+2*w)*g + (w+2*k)*selected
                # log2(4/3)>1/3, so this leaves exponential room.
                assert 6*log < selected*b
                checks += 1
    print("table-description inequalities", checks)


if __name__ == "__main__":
    rounding()
    penalty()
    count()
