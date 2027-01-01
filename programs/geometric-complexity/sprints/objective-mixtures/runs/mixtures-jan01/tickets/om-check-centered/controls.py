"""Exact adverse controls for om-check-centered, on the fixed incidence family.
The two-step data are prescribed. Neither the external signals nor the
internal capped feasibility bits are evaluated by the example.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

n, r, k = 36, 3, 9
H = n**4
C = 2 * H + 1
T = 10**70
pairs = list(combinations(range(k), 2))
masks = list(map(frozenset, combinations(range(k), r)))
V = {0, 1, 2}
tight = [A for A in masks if len(A & V) in (1, 2)]


def incidence(family):
    return [sum(i in A and j in A for A in family) for i, j in pairs]


def coeff(a, b, W):
    return [2*b*(1-a) + r*(a-b)*((i in W)+(j in W))
            + r*(r-1)*(i in W and j in W) for i, j in pairs]


def direct(a, b, W, A):
    h = len(W & A)
    return b*(1-a) + (a-b)*h + comb(h, 2)


def dot(c, w):
    return sum(x*y for x, y in zip(c, w, strict=True))


def center(w, j):
    return [t - w[j] for t in w]


m = incidence(tight)
one = incidence([{0, 1, 3}])
uniform = incidence(masks)
assert len(tight) == 63 and Counter(m) == {3: 15, 6: 3, 7: 18}
assert set(uniform) == {7}
D = [x - 3 for x in m]
w0 = [F(h, len(masks)) for h in uniform]
near = [((T-1)*h + F(x, 63))/T for h, x in zip(w0, m)]
c0 = coeff(0, 1, V)
assert sum(c0) == 18 and dot(c0, m) == 0 and dot(c0, D) == -54
assert all(dot(c0, incidence([A])) >= 0 for A in masks)
for w in (w0, near, [F(x, 63) for x in m]):
    assert sum(w) == comb(r, 2) and min(w) > 0
    assert w.count(min(w)) == (36 if w == w0 else 15)
    for j in range(len(pairs)):
        diff = center(w, j)
        assert (min(diff) == 0) == (w[j] == min(w))
        if w == w0:
            assert set(diff) == {0}
        elif w[j] == min(w):
            assert dot(c0, diff) < 0  # Outside the cone of all mask arrays.
    # The simplex term has ties, and every nonminimum index has a loss.
    assert all((-min(w)) - (-h) == h-min(w) >= 0 for h in w)
assert dot(c0, near) > 0 and dot(c0, center(near, near.index(min(near)))) == F(-54, 63*T)

# Embed the residuals at any minimizing position by putting zero back there.
N = 63*T+1
w = [F(T*x+y, N) for x, y in zip(m, one)]
j = w.index(min(w))
R0 = center(w, j)
v1 = D
v2 = [4*y-x for x, y in zip(D, one)]
a1 = max(map(abs, R0))
R1 = [4*x-a1*y for x, y in zip(R0, v1)]
a2 = max(map(abs, R1))
R2 = [4*x-a2*y for x, y in zip(R1, v2)]
assert w.count(min(w)) == 15 and min(w) == F(3*T, N)
assert v1[j] == v2[j] == 0 and set(R2) == {0}
assert (a1, a2) == (F(4*T+1, N), F(4, N)) and 0 < C*a2 <= a1
u = a2/a1
lam = 4*a1/a2
assert lam > T and max(abs(x/a1) for x in R1) == u
counts = Counter()
sums = {}
for a, b in product(range(2), repeat=2):
    for mask in range(2**k):
        W = {i for i in range(k) if (mask >> i) & 1}
        c = coeff(a, b, W)
        assert sum(map(abs, c)) <= H
        assert min(direct(a, b, W, A) for A in masks) >= 0
        for family, freq in ((tight, m), (masks, uniform), ([{0, 1, 3}], one)):
            assert dot(c, freq) == 6*sum(direct(a, b, W, A) for A in family)
        B = sum(c)
        assert dot(c, w) == dot(c, R0) + B*w[j] >= 0
        counts["words"] += 1
        if (a, b) != (0, 1):
            assert min(c) >= 0
            continue
        assert sums.setdefault(len(W), B) == B > 0
        s1, s2 = 3*B, -3*B
        t1, t2 = -dot(c, v1), -dot(c, v2)
        p0 = B*w[j]
        p1 = 4*p0 - a1*s1
        p2 = 4*p1 - a2*s2
        assert -H*a2 <= p1 == F(-3*B, N) < 0 and p2 == 0
        assert 4*p0/a1 + H*u <= s1 + F(1, 2)
        assert 4*p1/a2 == s2
        assert abs(dot(c, R1)) <= H*a2
        assert t1 <= s1
        if t1 < s1:
            counts["strict"] += 1
            assert 4*dot(c, w) >= a1-2*H*a2 > 0
        else:
            counts["ties"] += 1
            assert t2 == s2 and dot(c, w) == 0
        if W == V:
            assert t1 == s1 and t2 == s2
            for l, y in enumerate(w):
                assert v1[l]+R1[l]/a1+(4*p0/a1)/B == 4*y/a1
                assert v2[l]+lam*v1[l]+(4*p1/a2+lam*s1)/B == 16*y/a2
assert counts == {"words": 2048, "strict": 510, "ties": 2}
assert len(sums) == k+1
print("tied minima", w.count(min(w)), "centered sign", dot(c0, D),
      "negative first remainder in units of next scale", F(-3*sum(c0), 4))
print("words", counts["words"], "strict", counts["strict"], "ties", counts["ties"])

# Test the simultaneous dyadic equalities as relations. All eight-bit
# predicates are allowed, including the two constant and nonmonotone ones.
values = set()
for pred in product((0, 1), repeat=8):
    good = []
    for d in product((0, 1), repeat=3):
        pos = sum((1 << i)*v for i, v in enumerate(d))
        if all(1-d[i] == pred[(pos >> (i+1) << (i+1)) + (1 << i)-1]
               for i in range(3)):
            good.append(pos)
    pos, = good
    assert pos == 7 or pred[pos]
    assert pos == 0 or not pred[pos-1]
    values.add(pos-4)
assert len(values) == 8

# Native interpolation and rescaling. Include zero, fractional and
# noncontracting steps. Continuous invalidity allowances may persist.
for scales in product((0, 1, C, C**2), repeat=4):
    D0 = 0
    for i in range(3):
        a = scales[i]
        D0 += max(0, C*scales[i+1] - a)
        for old in scales[:i+1]:
            for bit in (0, F(1, 3), 1):
                x = old*bit
                lo, hi = max(0, a-(old-x)-D0), min(x, a)
                assert lo <= hi
                if D0 == 0 and min(x, old-x) == 0:
                    assert lo == hi == a*bit
# The upper copy can be clipped even at a negative incoming value.
for a, q, cut in product((0, a2, a1), (1, 4), (-8, 0, 7)):
    for prev in (-H*a, 0, T):
        local = min(0, prev)
        assert -H*a <= local <= prev
        assert 0 <= q*local-a*cut+(8+4*H)*a
print("dyadic predicates", 2**8, "scale tuples", 4**4, "reset inequalities passed")
