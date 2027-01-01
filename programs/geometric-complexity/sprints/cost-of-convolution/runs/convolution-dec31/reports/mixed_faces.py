"""Small real-linear implications, checked with rational arithmetic.

Rows are the supplied evaluations of degree at most two on subsets.
The tests use all directions annihilating the indicated tight masks.
No optimization instance or candidate presentation is required.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def add(a, b, t=1):
    v = dict(a)
    for i, x in b.items():
        v[i] = v.get(i, 0) + t*x
        if not v[i]:
            del v[i]
    return v


def sub(a, b):
    return add(a, b, -1)


def scaled(a, t):
    return {i: t*x for i, x in a.items() if t*x}


class Span:
    def __init__(self):
        self.basis = {}

    def residue(self, a):
        while a and (i := max(a)) in self.basis:
            a = add(a, self.basis[i], -a[i])
        return a

    def include(self, row):
        a = self.residue(row)
        if a:
            i = max(a)
            self.basis[i] = scaled(a, Q(1)/a[i])


def score(s):
    return {tuple(sorted(t)): 1 for i in range(3) for t in combinations(s, i)}


def pair(i, j):
    return {tuple(sorted((i, j))): 1}


def g(j):
    return (j-1)*(j-2)//2


def check(twins, second, redundant):
    r = 5
    zero = tuple(range(8, 15))
    nonzero = range(8)
    pin = 0
    # Bit literals in positions 1,...,4, two copies, and constant one.
    # Each tuple records the copied position and its opposite.
    masks = set()
    for p in (pin, 7):
        masks.add(frozenset([p]))
        masks.update(frozenset([p, j]) for j in nonzero)
    for i, j in ((1, 2), (3, 4), (5, twins[1]), (6, second[1])):
        masks.add(frozenset([i, j]))
        masks.update(frozenset([i, j, k]) for k in nonzero)
    span = Span()
    nrows = 0
    for s in masks:
        for pad in combinations(zero, r-len(s)):
            span.include(score(s.union(pad)))
            nrows += 1

    def padded(*s):
        acc = {}
        for pad in combinations(zero, r-len(s)):
            acc = add(acc, score(s+pad))
        return scaled(acc, Q(1, comb(len(zero), r-len(s))))

    c = padded()
    ell = {i: sub(c, padded(i)) for i in range(1, 5)}
    def entry(i, j):
        if not i or not j:
            return {}
        if i == 7 or j == 7:
            return c if i == j else ell[min(i, j)]
        if i == j:
            return ell[i]
        return add(sub(padded(i, j), c), add(ell[i], ell[j]))

    f, h, l = zero[:3]
    af = scaled(sub(add(pair(f,h), pair(f,l)), pair(h,l)), Q(1, 2))
    a = {i: sub(pair(i,f), af) for i in range(1, 15) if i != f}
    a[f] = af
    ids = [None, 1, 2, 3, 4, twins[0], second[0], 7] + [0]*7
    checks = 0
    for i, j in combinations(range(1, 15), 2):
        adjusted = sub(pair(i, j), add(a[i], a[j]))
        assert not span.residue(sub(adjusted, entry(ids[i], ids[j])))
        checks += 1
    # All linear, constant and cross terms of the remaining price list.
    for subset in ((), (1,), (3,), (1,3)):
        assert not span.residue(sub(padded(*subset),
            score(subset+zero[:r-len(subset)])))
    # A nonzero mixed evaluation really remains possible.
    assert span.residue(entry(1,3))
    # With just one padding we need not have the same filler identities.
    if redundant:
        short = Span()
        for s in masks:
            short.include(score(s.union(zero[:r-len(s)])))
        assert short.residue(sub(pair(8,9), add(a[8],a[9]))) or any(
            short.residue(sub(pair(i,j), add(a[i],a[j])))
            for i,j in combinations(zero,2))
    count = 0
    for x, y in product(range(2), repeat=2):
        v = [1,x,1-x,y,1-y]
        v += [v[twins[0]], v[second[0]], 1]+[0]*7
        for s in masks:
            assert g(sum(v[i] for i in s)) == 0
        for mask in ((), (1,), (3,), (1,3)):
            for eps in (Q(1,11), Q(1,5)):
                for delta in (Q(1,7), Q(1,3)):
                    loss = g(sum(v[i] for i in mask))
                    assert (1-delta)*0+delta*((1-eps)*0+eps*loss) == delta*eps*loss
                    count += 1
    return nrows, checks, count


def coupled():
    # Two linear choices on a face, with coefficient endpoints and
    # interior weights. Test the same selected child across mixtures.
    count = 0
    for a,b,c,d in product(range(4), repeat=4):
        for alpha, t in product((0, Q(1,3), 1), repeat=2):
            for u,v in product((0, 1), repeat=2):
                assert t*(alpha*a*u+(1-alpha)*b*u)+(1-t)*(alpha*c*v+(1-alpha)*d*v) <= (
                    t*(alpha*a+(1-alpha)*b)+(1-t)*(alpha*c+(1-alpha)*d))
                count += 1
    return count


if __name__ == '__main__':
    choices = [(1,2), (2,1), (3,4), (4,3)]
    rows = [check(u, v, True) for u,v in product(choices, repeat=2)]
    print('assignments, masks, pair identities, nested losses',
          len(rows), *map(sum, zip(*rows)))
    print('weighted inequalities', coupled())
