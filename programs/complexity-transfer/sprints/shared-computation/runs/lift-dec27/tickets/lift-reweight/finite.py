"""Exact short checks for the support and homogeneous degree arguments."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def ch(x, s):
    return (-1)**((s & x).bit_count())


def small_support():
    n = 8
    rows = [x for x in range(1 << n) if abs(n - 2*x.bit_count()) == 4]
    ratios = []
    for j in (1, 2):
        for sites in combinations(range(n), j):
            for signs in range(1 << j):
                count = sum(all(((x >> i) ^ (signs >> k)) & 1 == 0
                                for k, i in enumerate(sites)) for x in rows)
                ratios.append(F(count * (1 << j), len(rows)))
    assert max(ratios) == F(8, 7)
    assert all((n-2*x.bit_count())**2 == 2*n for x in rows)
    assert sum((n-2*x.bit_count())**2 for x in range(1 << n)) == (1 << n)*n
    # A single additional uniform row with zero score destroys the positive minimum.
    assert (n-2*(15).bit_count())**2 == 0
    print(len(rows), "rows,", len(ratios), "atom ratios, maximum", max(ratios),
          "universal squared ratio 2 at degree one")


def prefixes():
    ntests = polynomials = 0
    for n in range(1, 12):
        for d in range(n//2+1):
            for j in range(d+1):
                q = F(0)
                for t in range(d-j, d+j+1):
                    if (j+t-d) % 2 == 0:
                        a = (j+t-d)//2
                        q += F(comb(j, a)*comb(n-j, t-a), comb(n, t)*(2*j+1))
                assert F(1, 2*j+1) <= q <= 1
                ntests += 1
                if n > 6:
                    continue
                sets = [s for s in range(1 << n) if s.bit_count() == j]
                terms = {s: (s*5+2) % 13-7 for s in sets}
                cumulative = [F(0) for _ in range(1 << n)]
                counts = {s: F(0) for s in sets}
                for t in range(1 << n):
                    w = t.bit_count()
                    if not d-j <= w <= d+j:
                        continue
                    prob = F(1, comb(n, w)*(2*j+1))
                    which = [s for s in sets if (s ^ t).bit_count() == d]
                    for s in which:
                        counts[s] += prob
                    for x in range(1 << n):
                        r = sum(terms[s]*ch(x, s ^ t) for s in which)
                        cumulative[x] += prob*r*r
                assert set(counts.values()) == {q}
                assert sum(cumulative) == (1 << n)*q*sum(b*b for b in terms.values())
                for x, v in enumerate(cumulative):
                    assert v >= (q*sum(a*ch(x, s) for s, a in terms.items()))**2
                polynomials += 1
    print(ntests, "prefix window probabilities and", polynomials,
          "homogeneous projections checked at every word")


def block(w):
    # Toy odd trigonometric function with cos(theta)=4/5, sin(theta)=3/5.
    g = []
    for x in range(1 << w):
        r, s = F(1), F(0)
        for i in range(w):
            a = ch(x, 1 << i)
            r, s = (4*r-3*a*s)/5, (4*s+3*a*r)/5
        g.append(F(3, 4)*s)
    size = 1 << w
    coeff = [sum(z*ch(x, i) for x, z in enumerate(g))/size for i in range(size)]
    v = sum(c**2 for i, c in enumerate(coeff) if i.bit_count() <= 3)
    p = [sum(c*ch(x, i) for i, c in enumerate(coeff) if i.bit_count() <= 3)
         for x in range(size)]
    assert sum(g) == 0 and max(map(abs, g)) < 1
    assert sum(i.bit_count()*c*c for i, c in enumerate(coeff)) == sum(
        (g[x]-g[x ^ (1 << i)])**2 for x in range(size) for i in range(w))/(4*size)
    q = {}
    for a in (-1, 1):
        assert sum((1+a*z)*(a*t-1)**2 for z, t in zip(g, p))/size == 1-v
        q[a] = [((1+a*t)**2+F(1, 8))/(1+v+F(1, 8)) for t in p]
        assert sum(q[a]) == size and min(q[a]) > 0
    return g, q


def multiply():
    # Exhaust all ordered samples of length two at each of two overlapping scales.
    size = 64
    base = list(range(size))
    coarse, qc = block(6)
    fine, qf = block(3)
    c = [(1,), (-1,)]
    f = list(product((-1, 1), repeat=2))

    def vectors(signlist, fun, q, sites):
        return {s: ([prod(1+a*fun[y] for a, y in zip(s, sites(x))) for x in base],
                    [prod(q[a][y] for a, y in zip(s, sites(x))) for x in base])
                for s in signlist}
    vc = vectors(c, coarse, qc, lambda x: (x,))
    vf = vectors(f, fine, qf, lambda x: (x & 7, x >> 3))

    def samples(vec):
        for left, right in product(vec.values(), repeat=2):
            density = [(z+t)/2 for z, t in zip(left[0], right[0])]
            score = [(z+t)/2 for z, t in zip(left[1], right[1])]
            bad = [max(z, t) < 1 for z, t in zip(left[1], right[1])]
            assert sum(density) == sum(score) == size
            assert all(b or s >= F(1, 2) for b, s in zip(bad, score))
            fail = sum(a*int(b) for a, b in zip(density, bad))
            assert fail <= sum(z for d, q in (left, right)
                               for z, t in zip(d, q) if t < 1)/2
            yield density, score, bad
    pairs = 0
    before = [F(0), F(0)]
    after = [F(0), F(0)]
    for row, col in product(samples(vc), samples(vf)):
        pairs += 1
        for x in base:
            d = row[0][x]*col[0][x]
            for i, data in enumerate((row, col)):
                if data[2][x]:
                    before[i] += data[0][x]
                    after[i] += d
                else:
                    assert data[1][x] >= F(1, 2)
    assert before == after
    print(pairs, "list pairs, tilted score and bad-mass identities at both scales")


if __name__ == "__main__":
    small_support()
    prefixes()
    multiply()
