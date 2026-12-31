"""Integer and rational checks of three-coordinate averaging (Python stdlib)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(mask):
    a = mask
    while True:
        yield a
        if not a:
            return
        a = (a - 1) & mask


def layers(x, r):
    return [s for s in subsets(x) if s.bit_count() == r]


def table(a, b, case):
    t = (a & b).bit_count()
    if case == 0:  # unshifted canonical, a label shared by all positions
        return ((1-t)**2,)
    # Sum is one on disjoint pairs, at most one half on a single hit.
    total = 1 if not t else F(1, 2) if t == 1 else 4
    if case == 1:
        # Concentrate hit mass in one label, split disjoint mass nonuniformly.
        c = total if t else F(1 + ((a + 3*b) % 7), 8)
        return c, total - c
    # All mass on one label determined by both arguments.
    tag = (a.bit_count() + 2*b.bit_count() + a + b) % 3
    return tuple(total if j == tag else 0 for j in range(3))


def tv(p, q):
    return sum(abs(x-y) for x,y in zip(p, q)) / 2


def run(k, m, case):
    universe = (1 << k) - 1
    b = len(table(0, 0, case))
    tab = {(a, y):table(a, y, case) for a in range(1 << k) for y in range(1 << k)}
    pairs = 0
    kept = penalty = 0
    for s in layers(universe, m):
        p = [0]*b
        base = [(a, y, 3**(m-a.bit_count())) for a in subsets(s)
                for y in subsets(universe ^ s)]
        for a, y, w in base:
            for i, v in enumerate(tab[a,y]):
                p[i] += w*v
        p = [F(v, 4**m * 2**(k-m)) for v in p]
        assert sum(p) == 1
        for j in layers(s, 3):
            pairs += 1
            first = [0]*b
            given = [[0]*b for _ in range(4)]
            masses = [0]*4
            for a, y, w in base:
                hit = (a & j).bit_count()
                if not hit:
                    for i, v in enumerate(tab[a,y]):
                        first[i] += w*v
                masses[hit] += w
                for i, v in enumerate(tab[a,y|j]):
                    given[hit][i] += w*v
            assert [F(x, sum(masses)) for x in masses] == [F(x,64) for x in (27,27,9,1)]
            mid = [F(x, masses[0]) for x in first]
            x, y1, z, h = [[F(v, w) for v in row] for row, w in zip(given,masses)]
            assert sum(x) == sum(mid) == 1 and sum(y1) <= F(1,2)
            # Sample directly from the transferred split and force the new column bits.
            for label, law in [(0,mid), (j,x)]:
                w = [0]*b
                for a in subsets(s ^ j):
                    for y in subsets(universe ^ s):
                        for i, v in enumerate(tab[a,y|label]):
                            w[i] += v*3**(m-3-a.bit_count())
                assert [F(v, 4**(m-3)*2**(k-m)) for v in w] == law
            yes = 0
            for i in range(b):
                if 32*b*x[i] < 1 or 16*y1[i] > 9*x[i]:
                    continue
                mu = 27*x[i]+27*y1[i]+9*z[i]+h[i]
                signal = 27*x[i]-45*y1[i]+9*z[i]+9*h[i]
                assert mu <= 25*signal and mu*80*b >= 64
                yes += p[i]
            loss = tv(x,p)
            assert loss <= tv(x,mid)+tv(mid,p)
            assert yes >= F(1,9)-F(1,32)-loss
            kept += yes
            penalty += loss
    return pairs, kept/pairs, penalty/pairs


def frame():
    total = 0
    for m in range(3, 12):
        edges = list(combinations(range(m),2))
        for seed in range(17):
            w = {e:(seed*e[0]+e[1]*e[1]+seed)%11-5 for e in edges}
            left = sum(sum(w[e] for e in combinations(t,2))**2
                       for t in combinations(range(m),3))
            assert left <= 3*(m-2)*sum(x*x for x in w.values())
            total += 1
        assert comb(m,3)*3 == (m-2)*comb(m,2)
    return total


if __name__ == '__main__':
    for a in product((0,1),repeat=3):
        val = F(sum((1-4*u)*(1-4*v) for u,v in combinations(a,2)),3)
        assert val == [1,F(-5,3),1,9][sum(a)]
    assert 27 - 45 + 9 + 9 == 0  # all ones has no quadratic signal
    print('frame cases', frame())
    for case in range(3):
        print('case, splits with triple, retained mass, TV', case, *run(8, 5, case))
