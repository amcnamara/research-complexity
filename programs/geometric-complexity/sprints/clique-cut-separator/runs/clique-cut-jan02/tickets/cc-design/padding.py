"""Exact checks of forced-label deletion, padding and asymmetric alternatives."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def pairs(law, k):
    assert sum(law.values()) == 1
    return [sum(w for a, w in law.items() if i in a) for i in range(k)], {
        ij: sum(w for a, w in law.items() if set(ij) <= a)
        for ij in combinations(range(k), 2)}


def lift(y, r, active):
    k = 3*r
    d = [sum(w for ij, w in y.items() if i in ij) for i in range(k)]
    mass = 2*sum(y.values())
    z = {}
    for i, j in combinations(range(2*k), 2):
        if j < k:
            v = r*(r-1)*y[i, j]
        elif j not in active:
            v = 0
        elif i < k:
            v = r*d[i]
        elif i in active:
            v = mass
        else:
            v = 0
        assert v >= 0
        z[i, j] = Q(v, mass)
    h = [Q(sum(w for ij, w in z.items() if i in ij), r+len(active)-1)
         for i in range(2*k)]
    return h, z


def padding(r):
    k = 3*r
    law = {frozenset(range(r)): Q(7, 19), frozenset(range(r, 2*r)): Q(1, 19),
           frozenset(range(0, 2*r, 2)): Q(11, 19)}
    _, data = pairs(law, k)
    y = {ij: int(19*w) for ij, w in data.items()}
    dummy = set(range(k, k+r))
    patterns = set()
    for removed in combinations(sorted(dummy), r//2):
        for i in range(len(removed)+1):
            active = dummy-set(removed[:i])
            expected = pairs({a | active: w for a, w in law.items()}, 2*k)
            actual = lift(y, r, active)
            assert actual == expected
        patterns.add(frozenset(i for i in dummy if actual[0][i]))
    assert len(patterns) == comb(r, r//2)
    return len(patterns)


def nonsymmetric():
    # Two compulsory labels 0,1. Pairings on four other labels have identical means.
    a = {frozenset((0, 1, 2, 3)): Q(1, 2), frozenset((0, 1, 4, 5)): Q(1, 2)}
    b = {frozenset((0, 1, 2, 4)): Q(1, 2), frozenset((0, 1, 3, 5)): Q(1, 2)}
    root = {mask: w/2 for mask, w in (a | b).items()}
    k = 12
    h, z = pairs(root, k)
    children = {}
    for i in range(6):
        law = [a, b][i] if i < 2 else root
        child = {mask-{i}: w/h[i] for mask, w in law.items() if i in mask}
        ch, cz = pairs(child, k)
        assert all(h[i]*ch[j] == z[tuple(sorted((i, j)))] for j in range(k) if i != j)
        children[i] = cz
    for e in z:
        assert sum(h[i]*cz[e] for i, cz in children.items()) == 2*z[e]
    assert z[2, 3] == Q(1, 4) and children[0][2, 3] == Q(1, 2)
    assert h[0]*children[0][2, 3] != h[2]*children[2][0, 3]


def tagged(y, r, active):
    """Integer representative, then normalize as a state with r+|active| slots."""
    k = 3*r
    fillers = set(range(4*r, 5*r+1))
    w = {i: 2**(i-k) for i in active}
    c = 2**(r+1)
    total = c+sum(w.values())
    data = 2*sum(y.values())
    d = [sum(v for ij, v in y.items() if i in ij) for i in range(k)]
    z = {}
    for i, j in combinations(range(2*k), 2):
        edge = (i, j)
        if j < k:
            v = c*r*(r-1)*y[edge]
        elif i < k and j in active:
            v = c*r*d[i]
        elif i in active and j in active:
            v = data*(total-w[i]-w[j])
        elif i in active and j in fillers:
            v = data*(total-c-w[i])
        elif i in fillers and j in fillers:
            v = data*(total-c)
        else:
            v = 0
        assert v >= 0
        z[edge] = Q(v, total*data)
    h = [sum(v for e, v in z.items() if i in e)/(r+len(active)-1) for i in range(2*k)]
    assert all(h[i] == 1-Q(w[i], total) for i in active)
    return h, z


def marker_paths(r):
    k = 3*r
    first = frozenset(range(r))
    second = frozenset(range(1, r+1))
    y = {e: int(set(e) <= first)+3*int(set(e) <= second)
         for e in combinations(range(k), 2)}
    markers = frozenset(range(k, 4*r))
    fillers = frozenset(range(4*r, 5*r+1))
    c = 2**(r+1)
    signatures, numbers = set(), set()
    for omitted in combinations(sorted(markers), r//2):
        active = markers-set(omitted)
        total = c+sum(2**(i-k) for i in active)
        law = {first | active: Q(c, 4*total), second | active: Q(3*c, 4*total)}
        for j in active:
            law[fillers | (active-{j})] = Q(2**(j-k), total)
        h, z = tagged(y, r, active)
        assert pairs(law, 2*k) == (h, z)
        high = {h[j] for j in active}
        assert high.isdisjoint(numbers)
        numbers.update(high)
        assert sorted(high) == sorted(h)[-len(active):]
        signatures.add(tuple(sorted(h)))
    assert len(signatures) == comb(r, r//2)
    return len(signatures)


def negative():
    r = 5
    for bits in (3, 37, 257, 2048):
        eps = Q(1, 2**bits)
        za = Q(1, 2)-eps/8
        zab = (r-1)*Q(3, 2)-2*za
        zb = comb(r, 2)-za-zab
        masses = [zb/comb(2*r, 2), zab/(2*r*r), za/comb(r, 2)]
        scale = 1
        for w in masses:
            scale *= w.denominator
        y = {(i, j): int(scale*masses[(i < r)+(j < r)])
             for i, j in combinations(range(3*r), 2)}
        for t in range(1+r//2):
            active = set(range(3*r+t, 4*r))
            h, z = lift(y, r, active)
            assert 1-sum(h[:r])+sum(z[e] for e in combinations(range(r), 2)) == -eps/8
            h, z = tagged(y, r, active)
            cut = [*range(r), 4*r]
            c = 2**(r+1)
            alpha = Q(c, c+sum(2**(i-3*r) for i in active))
            assert 1-sum(h[i] for i in cut)+sum(z[e] for e in combinations(cut, 2)) == (
                -alpha*eps/8)


if __name__ == "__main__":
    print("Distinct padded end supports", [padding(r) for r in range(3, 8)])
    print("Unlabelled marker signatures", [marker_paths(r) for r in range(3, 8)])
    nonsymmetric()
    negative()
    print("Asymmetric exchange and 24 strict padded losses passed")
