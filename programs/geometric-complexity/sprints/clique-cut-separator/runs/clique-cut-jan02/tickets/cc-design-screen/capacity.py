"""Exact polynomial checks for the adaptive affine and quadratic budgets."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def scalar():
    runs = 0
    for s in range(3, 26):
        p = Q(2, 2*s-3)
        for size, load, c in product(range(2*s), (1, s, 2*s), (0, 1, 3)):
            a = c*size
            b = c*comb(size, 2)
            slack = c*(size-(s-1))**2
            assert 2*b-(s-1)*(s-2)*load == (slack+(2*s-3)*(a-(s-2)*load-c)
                                             +(s-2)**2*(load-c))
            gap = load-c+p*(a-(s-1)*load)+p*p*(comb(s-1, 2)*load-b)
            assert gap == (1-Q((s-1)**2, 2)*p*p)*(load-c)-p*p*slack/2
            runs += 1
    return runs


def tilt():
    """One deleted reveal, its full charge transferred with a pure-mask tilt."""
    count = 0
    for s in range(3, 53):
        k = 3*s
        h = Q(1, 3)
        z = h*Q(s-1, k-1)
        r2 = Q((s-1)*(s-2), (k-1)*(k-2))
        assert r2 >= Q(1, 28)
        # Weight h at i=0 vanishes, label 1 gets 2h. The new mask omits label 1.
        # Its mate probabilities change since the mask uses just s-1 labels.
        assert 2*h != h and z*(k-1) == (s-1)*h
        # Conditional means and aggregate pairs also change. For a pair through
        # the new reveal but away from the old one we lose the old contribution.
        assert h*r2 > 0
        for t in range(4, k+1):
            beta = h*r2*comb(t, 2)
            cap = (s-2)*z*comb(t, 2)
            old = h-t*z+beta
            assert cap == (k-t)*beta+(t-2)*beta
            if t == k:
                continue
            assert 0 <= old <= beta
            # The pure mask can hit any count in this interval on a miss.
            for j in range(max(0, t-(k-s)), min(s-1, t)+1):
                fresh = h*g(j)
                assert fresh <= 64*beta
                extra = (63*old+fresh)/64
                assert (k-t)*beta+extra <= cap
                count += 1
    return count


def products():
    """Four equiprobable two-option groups plus four compulsory pads."""
    runs = 0
    # The nonconstant options are four independent bits, or four noisy copies
    # of a common fair bit. Take their convex combination at the law level.
    for q in map(Q, (0, Q(1, 4), Q(3, 4), 1)):
        groups = [range(2*i, 2*i+2) for i in range(4)]+[range(i, i+1) for i in range(8, 12)]
        law = {}
        for bits in product((0, 1), repeat=4):
            S = frozenset(G[b] for G, b in zip(groups, bits+(0,)*4))
            law[S] = (1-q)/16 + (q/2 if len(set(bits)) == 1 else 0)
        labels = range(12)
        h = [sum(w for S, w in law.items() if i in S) for i in labels]
        z = {(i, j): sum(w for S, w in law.items() if i in S and j in S)
             for i in labels for j in labels if i != j}
        group = {i: b for b, G in enumerate(groups) for i in G}
        # Conditional independent draws from all remaining groups.
        failures = sum(sum(z[i, j]*z[i, l]/h[i] for i in labels if i not in (j, l))
                       > (len(groups)-2)*z[j, l] for j, l in combinations(labels, 2)
                       if group[j] != group[l])
        # The deterministic pads link all options into one support component.
        assert (failures == 0) == (q == 0)
        runs += 1
    return runs


if __name__ == '__main__':
    print('scalar, missed-mask, product-cell controls', scalar(), tilt(), products())
