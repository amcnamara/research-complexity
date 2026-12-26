"""Check interpolation and distinct losses on all conservative three-bit maps."""
from pairs import maps, bits
from itertools import combinations_with_replacement
from math import log, sqrt

TOL = 1e-10


def submasks(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y-1) & x


def small():
    xs = range(8)
    tests = deletions = 0
    for f in combinations_with_replacement(maps(3),6):
        if any(sum(h[x] for h in f) != 2*x.bit_count() for x in xs):
            continue
        for mask in range(64):
            w = [h for j,h in enumerate(f) if (mask >> j) & 1]
            g = [sum(1-h[x] for h in w) for x in xs]
            def slope(p):
                return sum((g[x^i]-g[x])*p**(x.bit_count()-1)*(32-p)**(3-x.bit_count())
                           for x in xs for i in bits(3) if x&i)
            def value(p):
                return sum(g[x]*p**x.bit_count()*(32-p)**(3-x.bit_count()) for x in xs)
            # K=M=4, u=d=1/32. Slopes scaled by 32^2, losses by 32^3.
            assert 0 <= slope(15)**2 <= 2*slope(17)*slope(13)
            assert 0 <= value(15)-value(16)
            assert (value(15)-value(16))**2 <= value(16)*32**3
            tests += 1
            for x in xs:
                if g[x]:
                    continue
                r = [sum(1-h[x^i] for i in bits(3) if x&i) for h in w]
                assert sum(r) <= 2*x.bit_count()
                # Delete with probability 1/16. Scale both sides by 16^3.
                after = sum(g[y]*15**y.bit_count() for y in submasks(x))*16**(3-x.bit_count())
                distinct = sum(16**3-15**u*16**(3-u) for u in r)
                assert after >= distinct >= 128*sum(r)
                deletions += 1
    return tests, deletions


def hybrids():
    # Four-bit sorted outputs with a repeated vector. Require both rank-two entries.
    xs = range(16)
    counts = [x.bit_count() for x in xs]
    high = [x for x in xs if counts[x] >= 2]
    n = 0
    for code in range(1,1 << len(high)):
        fam = [x for j,x in enumerate(high) if code >> j & 1]
        d = log(16/len(fam))
        for live in (1,2,4,8):
            groups = {}
            for x in fam:
                groups.setdefault(x & ~live,[]).append(x)
            e = sum(len(v)*log(2/len(v)) for v in groups.values())/len(fam)
            a = sum(len(v)*log(8*len(v)/len(fam)) for v in groups.values())/len(fam)
            assert abs(e+a-d) < TOL
            # Channel deletes each live 1 with probability 1/8. Pay two for a miss.
            for s in (0,1/8):
                before = sum(2*s for x in fam if counts[x] == 2 and x&live)/len(fam)
                fair = sum(len(v)*(1+s) for y,v in groups.items() if counts[y] == 1)/len(fam)
                assert abs(fair-before) <= sqrt(2*e)+TOL
                all_fair = sum(1+s if counts[y] == 1 else 2*(counts[y] == 0)
                               for y in xs if not y&live)/8
                assert abs(all_fair-fair) <= sqrt(6*a)+TOL
                n += 1
    return n


if __name__ == "__main__":
    print("conjunctions, high words", small())
    print("hybrid comparisons", hybrids())
