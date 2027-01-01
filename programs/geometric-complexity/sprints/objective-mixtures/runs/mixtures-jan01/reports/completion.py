"""Exact checks for the fixed-dictionary obstruction, independent of any starting lift."""
from itertools import combinations, product
from collections import Counter

counts = Counter()


def g(j):
    return (j - 1) * (j - 2) // 2


def edges(m):
    return list(combinations(range(m + 1), 2))


def products(signs):
    return [signs[i] * signs[j] for i, j in combinations(range(len(signs)), 2)]


def coefficients(bits):
    # Four times the coefficients of g as a polynomial in the OTHER signs.
    w = sum(bits)
    return [4 - 2*w + w*(w-1)//2] + [b*(w-3) for b in bits] + products(bits)


for m in range(1, 5):
    K = 10*(m+2)**2
    pairs = edges(m) + [(0, m+1)]
    N = len(pairs)-1
    for a in product((0, 1), repeat=m):
        sa = (1,) + tuple(2*x-1 for x in a) + (1,)
        alpha = [sa[i]*sa[j] for i, j in pairs]
        for b in product((0, 1), repeat=m):
            sb = tuple(2*x-1 for x in b)
            tau = list(sb) + products(sb)
            hit = sum(x*y for x, y in zip(a, b))
            expected = 4*g(hit)
            assert sum(x*y for x, y in zip(coefficients(a), [1]+tau)) == expected
            c = coefficients(b)
            assert sum(x*y for x, y in zip(c, [1]+alpha[:-1])) == expected
            counts["contrasts"] += 1
            for t in product((-1, 0, 1), repeat=m+2):
                eta = tuple(x if x else 1 for x in t)
                beta = [eta[i]*eta[j] for i, j in pairs]
                u = [t[i]*t[j] for i, j in pairs]
                provisional = c[0] + sum(x*y for x, y in zip(c[1:], beta))
                assert provisional >= 0
                local = [4*K*(1-x*y)+z*(x-w)
                         for x, y, z, w in zip(alpha, u, c[1:]+[0], beta)]
                assert min(local) >= 0
                assert provisional + sum(local) == expected + 4*K*sum(
                    1-x*y for x, y in zip(alpha, u))
                counts["payments"] += 1
    if m <= 3:
        # Units delta=10N. Values are +/- delta or +/- (delta - 1).
        d = 10*N
        for f in product((d, d-1, -d, 1-d), repeat=N):
            signs = [1 if x > 0 else -1 for x in f]
            valid = signs == signs[:m] + products(signs[:m])
            triple = max([0] + [a*f[i]+b*f[j]-a*b*f[k]
                                 for k, (i, j) in enumerate(combinations(range(m), 2), m)
                                 for a, b in product((-1, 1), repeat=2)])
            assert (triple <= 2*d) == valid
            counts["guards"] += 1

# Test four-mask exchange on actual fixed-cardinality masks, with a nonempty filler.
for s, t in product((0, 1), repeat=2):
    for bits in product((0, 1), repeat=9):
        read = lambda i, j: g(s+1-t+bits[8]+bits[i]+bits[j])
        for i, j in combinations(range(0, 8, 2), 2):
            delta = read(i, j)-read(i+1, j)-read(i, j+1)+read(i+1, j+1)
            assert delta == (bits[i]-bits[i+1])*(bits[j]-bits[j+1])
            counts["mask exchanges"] += 1
print(dict(counts))
