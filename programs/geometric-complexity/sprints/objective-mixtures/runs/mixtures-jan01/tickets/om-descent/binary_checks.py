"""Exact tests for binary.md. Direct size-five masks on fifteen labels."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

r = 5
X = (0, 1, 2)
A = (3, 4, 5)
Y, W, BAR = 6, 7, 8
FILL = tuple(range(9, 15))
I = range(len(X))


def loss(a, z):
    h = len(a & z)
    return (h-1)*(h-2)//2


def directions():
    count = 0
    for a in map(set, combinations(range(3*r), r)):
        for i, j in product(I, repeat=2):
            base = {A[i], BAR}
            left = base | {Y}
            right = base | set(X) - {X[j]}
            v = loss(a, left | {X[j]}) - loss(a, left)
            w = loss(a, right | {X[j]}) - loss(a, right)
            z = (X[j] in a)
            assert v == z*(-1+(A[i] in a)+(Y in a)+(BAR in a))
            assert w == z*(-1+(A[i] in a)+len((set(X)-{X[j]}) & a)+(BAR in a))
            assert v-w == z*((Y in a)-len((set(X)-{X[j]}) & a))
            count += 1
    assert count == comb(3*r, r)*len(X)*len(A)
    return count


def blocks():
    dual = tied = padded = 0
    for bits in product(range(2), repeat=len(X)*len(A)):
        marks = [{A[i] for i in I if bits[j*len(A)+i]} for j in I]
        masks = [{X[j], Y} | marks[j] | set(FILL[:r-2-len(marks[j])]) for j in I]
        for j, l in product(I, repeat=2):
            a = masks[l]
            assert len(a) == r
            assert (X[j] in a)*((Y in a)-len((set(X)-{X[j]}) & a)) == (l == j)
            dual += 1
        for i, s in product(I, range(2)):
            free = [X[j] for j in I if (A[i] in marks[j]) == s]
            fixed = {A[i]} | ((set(X)-set(free)) if s else {Y})
            labels = free + [W]
            subsets = [set(c) for k in range(len(labels)+1) for c in combinations(labels, k)]
            for word in subsets:
                z = fixed | word | (set() if W in word else {BAR})
                for a in masks:
                    assert len(a & z) in (1, 2)
                    assert loss(a, z) == 0
                    tied += 1
                for u in subsets:
                    # This step uses the same padding for every word.
                    b = u | set(FILL[:r-len(u)])
                    assert len(b) == r and loss(b, z) == loss(u, word)
                    padded += 1
    return dual, tied, padded


def rank(columns):
    pivots = {}
    for col in columns:
        v = list(map(Fraction, col))
        for j in sorted(pivots):
            if v[j]:
                v = [x-v[j]*y for x, y in zip(v, pivots[j], strict=True)]
        for j, x in enumerate(v):
            if x:
                pivots[j] = [y/x for y in v]
                break
    return len(pivots)


def dense_errors():
    """A tight example for (6) as a linear implication free of geometry."""
    for e in range(1, 6):
        m = 5*e
        n = 3*e
        # Split a dense Vandermonde matrix with 2e rows into two
        # rank-e pieces. Make each piece nonzero at every changed item.
        u = [[j**i if i < e else 0 for i in range(4*e)] for j in range(1, n+1)]
        v = [[-j**i if e <= i < 2*e else 0 for i in range(4*e)] for j in range(1, n+1)]
        c = [[x-y for x, y in zip(a, b, strict=True)] for a, b in zip(u, v, strict=True)]
        c += [[int(i == j) for i in range(4*e)] for j in range(2*e, 4*e)]
        assert all(any(a) and any(b) for a, b in zip(u, v, strict=True))
        assert rank(u) == rank(v) == e
        assert len(c) == m and rank(c) == m-e and rank(c[:n]) == n-e == 2*e
    return e


if __name__ == "__main__":
    print("item comparisons", directions())
    print("dual, tied, padded", blocks())
    print("dense error fixtures", dense_errors())
