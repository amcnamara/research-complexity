"""Exact checks at r=4 of switch, loss, simultaneous payments and witnesses."""

from fractions import Fraction as Q
from itertools import combinations


r = 4
k = 3*r
switch, pin = 0, 1
free = list(range(2, r))
fillers = list(range(r, k))
pairs = list(combinations(range(k), 2))
d = len(pairs)
N, M = 4, 5
knots = (0, Q(1, 2), 1)
delta = Q(1, 100)
eps = Q(1, 100000)


def mixture(mask):
    return Q(int(switch in mask)), tuple(Q(int(i in mask and j in mask)) for i, j in pairs)


def mix(a, b, t):
    return ((1-t)*a[0]+t*b[0],
            tuple((1-t)*x+t*y for x, y in zip(a[1], b[1], strict=True)))


def data(payload):
    left = [pin, *payload]
    need = r-len(left)
    return mix(mixture(left + fillers[:need]),
               mixture(left + fillers[1:need+1]), Q(1, 2))


def slope(word):
    return [int(i in word and j in word)-Q((i in word)+(j in word), r-1) for i, j in pairs]


def raw(y, L):
    return 1+sum(x*a for x, a in zip(y, L, strict=True))


subsets = [x for n in range(len(free)+1) for x in combinations(free, n)]
W = [slope(x) for x in [*subsets, (pin,)]]
ref = mixture([switch, *fillers[:r-1]])
anchors = [data(x) for x in subsets]
pure = [mixture(x) for x in combinations(range(k), r)]


def check(anchor, row, must_win=False):
    s, y = row
    a = anchor[1]
    j0 = a.index(Q(1, 2))
    B = (s/2-delta)/d
    T, reserve, corrections = 0, 0, []
    for i, u in enumerate(a):
        term = 0
        for knot in knots:
            D = y[i]-(1-s)*knot-s*ref[1][i]
            values = [-M*D, M*D, B]
            picked = 2 if u == knot else int(u > knot)
            if must_win:
                assert values[picked] > max(v for j, v in enumerate(values) if j != picked)
            term += max(values)-values[picked]
        T += term
        z = y[i]-(1-s)*u-s*ref[1][i]
        corrections.append(z)
        b = term-N*abs(z)+B
        if i == j0 and s == 0 and row in pure:
            b -= eps
        assert b >= 0
        reserve += b
    assert T >= delta-s/2
    if must_win:
        assert T == 0
    if anchor == row:
        assert T == delta
    scalar = s*(Q(1, 2)+delta)-(1-s)*eps
    if scalar < 0:
        assert T > delta/2
    for L in W:
        G = raw(y, L)
        A = raw(a, L)
        assert G >= 0 and raw(ref[1], L) == 1
        slopes = sum(N*abs(x)+x*l for x, l in zip(corrections, L, strict=True))
        paid = (1-s)*(A+delta+eps)+slopes+reserve+max(0, scalar)
        assert G+T <= paid <= (1+2*eps/delta)*(G+T)
        if row in pure or T == 0:
            assert paid == G+T
        repaired = (1-s)*A+slopes+reserve+s/2+delta
        if s == 0 and row in pure:
            repaired += eps
        assert repaired == G+T


def run():
    for a in anchors:
        for row in pure:
            check(a, row)
        for b in anchors:
            check(a, b)
        for t in (0, eps, 2*delta, Q(1, 10), Q(1, 2), 1):
            check(a, mix(a, ref, t), t == Q(1, 10))
        # A genuine full-support price arbitrarily near the winning point.
        bary = Q(r, k), (Q(r*(r-1), k*(k-1)),)*d
        check(a, mix(mix(a, ref, Q(1, 10)), bary, Q(1, 10**7)), True)
        e = delta+eps/2
        # One illustrative augmentation is the constant and the pin test.
        assert raw(a[1], W[0]) == 1 and raw(a[1], W[-1]) == 0
        assert (1+e)-e == 1 and (1+e)+e <= 2
        for x, y in zip(W[0], W[-1], strict=True):
            for sign in (-1, 1):
                assert (1+e)*(N+sign*y)-e*(N+sign*x) >= 0
        assert delta+eps-e == eps/2 and delta-e == -eps/2
    print("anchors", len(anchors), "pure masks", len(pure),
          "marked words", len(W), "price cases per anchor", len(pure)+len(anchors)+7,
          "signed loss", -eps/2)


if __name__ == "__main__":
    run()
