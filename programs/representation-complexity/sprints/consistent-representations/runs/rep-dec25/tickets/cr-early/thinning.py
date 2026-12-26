"""Exhaustive small checks for thinning.md. Python 3.12+, standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import comb, fsum, lgamma, log, log1p, sqrt


def binomial(s, t, k):
    return [comb(s, i)*t**i*(1-t)**(s-i) if i <= s else 0 for i in range(k+1)]


def information(k, t, law):
    # Every pool size, with a uniformly random k-subset of k².
    n = k*k
    for l in range(n+1):
        mix = [comb(l, j)*comb(n-l, k-j)/comb(n, k) for j in range(k+1)]
        mu = fsum(j*p for j, p in enumerate(mix))
        assert fsum((j-mu)**2*p for j, p in enumerate(mix)) <= mu+1e-12
        marginal = [fsum(u*row[y] for u, row in zip(mix, law)) for y in range(k+1)]
        info = fsum(u*r*log(r/marginal[y]) for u, row in zip(mix, law) if u
                    for y, r in enumerate(row) if r)
        assert info <= min(log1p(k), t-log1p(-t)) + 1e-10
        if mu > 0:
            def divergence(row, m):
                return fsum(p*(log(p)+m-y*log(m)+lgamma(1+y))
                            for y, p in enumerate(row) if p)

            v = fsum(u*divergence(row, mu*t) for u, row in zip(mix, law) if u)
            assert abs(v - info - divergence(marginal, mu*t)) < 1e-10
            assert v <= t-log1p(-t) + 1e-10
    for j in range(1, k+1):
        assert divergence(law[j], j*t) <= -log1p(-t) + 1e-10
    return n+1


def pairs(k, t, law):
    v = 1+k*(1-t)/t
    aff = {}
    for i, j in product(range(k+1), repeat=2):
        a = fsum(sqrt(x*y) for x, y in zip(law[i], law[j]))
        d = t*(i-j)
        assert d*d <= 2*(1-a)*(4*k*t*(1-t)+d*d)+1e-11
        aff[i, j] = a
    # Four-cell histograms with different support sizes and concentrated changes.
    hist = [tuple(seq.count(i) for i in range(4))
            for seq in combinations_with_replacement(range(4), k)]
    masks = list(product((0, 1), repeat=4))
    counts = [[sum(i*j for i, j in zip(h, m)) for m in masks] for h in hist]
    for i, j in combinations(range(len(hist)), 2):
        r = sum((x-y)**2 for x, y in zip(hist[i], hist[j]))
        s = sum(x != y for x, y in zip(hist[i], hist[j]))
        vals = [x-y for x, y in zip(counts[i], counts[j])]
        assert 4*sum(x*x for x in vals) == r*len(vals)
        assert 16*sum(x**4 for x in vals) <= 3*r*r*len(vals)
        assert max(vals.count(z) for z in vals)*2**s <= len(vals)*comb(s, s//2)
        rho = fsum(aff[x, y] for x, y in zip(counts[i], counts[j]))/len(vals)
        assert -log(rho) >= min(1, r/v)/1000
        assert -log(rho) >= log1p(s/v)/2000
    return comb(len(hist), 2)


def columns():
    # Balanced address placement. Check padding even on unused labels.
    nchecks = 0
    for b in range(1, 8):
        k = 5*2**b
        for j in range(b):
            left = {i for i in range(2**b) if i >> j & 1}
            left.update(range(2**b, 2**b + k//2-len(left)))
            assert len(left) == k//2
            assert all((i in left) == bool(i >> j & 1) for i in range(2**b))
            nchecks += 1
    return nchecks


if __name__ == '__main__':
    sizes = comparisons = 0
    for k, t in product((2, 3, 4, 6, 8), (1e-5, .05, .5, .9, 1-1e-6)):
        law = [binomial(s, t, k) for s in range(k+1)]
        sizes += information(k, t, law)
        comparisons += pairs(k, t, law)
    print('pool sizes', sizes, 'histogram comparisons', comparisons, 'layouts', columns())
