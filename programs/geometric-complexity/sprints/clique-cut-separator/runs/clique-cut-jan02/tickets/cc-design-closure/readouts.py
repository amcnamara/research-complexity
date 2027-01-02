"""Finite checks of the structured input families in readouts.md."""

from collections import Counter
from itertools import combinations, product
from math import comb, gcd


def rank(rows):
    """Integer elimination with primitive rows."""
    basis = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = v
                break
            w = basis[i]
            v = [w[i]*a - v[i]*b for a, b in zip(v, w)]
            d = gcd(*v)
            if d > 1:
                v = [a//d for a in v]
    return len(basis)


def inclusion(k, r, t):
    subsets = list(map(set, combinations(range(k), t)))
    values = ([int(j.issubset(a)) for j in subsets] for a in combinations(range(k), r))
    assert rank(values) == comb(k, t)
    core = set(range(k-r+t, k))
    test = [j for j in subsets if not j & core]
    assert len(test) == comb(k-r+t, t)
    assert all((j <= (a | core)) == (j == a) for a in test for j in test)
    return len(subsets)


def facets(r):
    k = 3*r
    edges = list(combinations(range(k), 2))
    for l in (r, 2*r-1):
        cut = set(range(l))
        form = [(r-1)*(r*int(i in cut and j in cut))-r*(int(i in cut)+int(j in cut))+2
                for i, j in edges]

        def tight():
            for j in (1, 2):
                for a in combinations(range(l), j):
                    for b in combinations(range(l, k), r-j):
                        mask = set(a+b)
                        v = [int(i in mask and j in mask) for i, j in edges]
                        assert not sum(x*y for x, y in zip(form, v))
                        yield v

        assert rank(tight()) == len(edges)-1
    return len(edges)-1


def trade(r):
    """The two averages agree on all input pairs and differ on one triple."""
    core = list(range(6, r+3))
    masks = [(set(core+[2*i+b for i, b in enumerate(bits)]), (-1)**sum(bits))
             for bits in product((0, 1), repeat=3)]
    for j in (0, 1, 2):
        for q in combinations(range(3*r), j):
            assert not sum(sign for a, sign in masks if set(q) <= a)
    assert sum(sign for a, sign in masks if {0, 2, 4} <= a) == 1


def pure(r):
    # Complete nonfiller patterns of the pinned image, at smaller scale.
    m = 3*r+2
    T = tuple(range(m+1))
    U = tuple(range(m+1, 3*m+1))
    a, c = T[:2]
    chosen = U[:2*r:2]+U[-4::2]
    types = [[(i,) for i in T], list(combinations(T, 2)), list(product(T, U)),
             [(i, i+1, j) for i in U[::2] for j in U if j not in (i, i+1)]]
    total = 16*(m+1)*m*2*m*(2*m-2)
    law = Counter()
    for group in types:
        assert total % (4*len(group)) == 0
        for atom in group:
            law[frozenset(atom)] += total//(4*len(group))
    law[frozenset(chosen)] += 1
    for i in chosen:
        law[frozenset([a, i])] -= 1
    law[frozenset([a])] += len(chosen)-1
    law[frozenset([a, c])] += 1
    law[frozenset([c])] -= 1
    assert sum(law.values()) == total and min(law.values()) > 0
    assert all(sum(v for atom, v in law.items() if i in atom)*2*m == total for i in U)
    # Count prefix contributions with multiplicity at all-plus data
    # coordinates. The cut selects every minus and every marker.
    mass, weighted = Counter(), Counter()
    origin = set(T + U[1::2])
    for atom, prob in law.items():
        h = len(atom & origin)
        options = sorted(atom.intersection(U[:-4:2]))
        for j in range(len(options)+1):
            for prefix in combinations(options, j):
                mass[prefix] += prob
                weighted[prefix] += prob*(h-1)*(h-2)//2
    assert weighted[()] == 1
    count = 0
    for t in range(r+1):
        for prefix in combinations(U[:-4:2], t):
            assert weighted[prefix] == int(set(prefix) <= set(chosen))
            if t >= 3:
                assert mass[prefix] == weighted[prefix]
            count += 1
    return count


if __name__ == "__main__":
    print("Inclusion ranks", [inclusion(9, 3, t) for t in (1, 2, 3)], inclusion(12, 4, 3))
    print("Tight spans", [facets(r) for r in (3, 4)])
    for r in (3, 6, 9):
        trade(r)
    print("Parity trades passed, pure prefix counts", [pure(r) for r in (3, 4, 6)])
