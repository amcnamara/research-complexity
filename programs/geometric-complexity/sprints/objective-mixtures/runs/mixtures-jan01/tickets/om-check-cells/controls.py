"""Incidence and arithmetic controls for the original-vertex cell review.
No input outside the stated triple and coloring family is used.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial

# Three banks of two labels each. In corner order, adjacent indices
# in range(6) carry the two labels of one bank.
corners = tuple(product((0, 1), (2, 3), (4, 5)))
even = [t for t in corners if sum(t) % 2 == 0]
odd = [t for t in corners if sum(t) % 2 == 1]
triples = tuple(combinations(range(6), 3))


def edges(t):
    return tuple(combinations(t, 2))


def price(side):
    return Counter(p for t in side for p in edges(t))


assert price(even) == price(odd) and set(even).isdisjoint(odd)
assert len(price(odd)) == 12 and set(price(odd).values()) == {1}
# The 20 heights are generic. The unperturbed integral part gives the
# odd side a lower total. The perturbations dominate their own tails.
d = comb(6, 2)
base = factorial(d)+2
h = {t: (t not in odd)+F(1, base**i) for i, t in enumerate(triples, 1)}
q = {p: F(0) for p in combinations(range(6), 2)}
for t in odd:
    q[t[:2]] = h[t]
assert set(q) == set(combinations(range(6), 2))
for eps in (-F(1, 4), F(0), F(1, 4)):
    r = dict(q)
    r[0, 1] = eps
    readings = {t: sum(r[p] for p in edges(t)) for t in triples}
    assert max(map(abs, r.values())) < 3*factorial(d)
    assert all(readings[t] <= h[t] for t in triples)
    assert {t for t in triples if readings[t] == h[t]} == set(odd)
    assert sum(readings[t] for t in even) == sum(h[t] for t in odd)
    assert sum(readings[t] for t in even) < sum(h[t] for t in even)
print("tied points", 3, "tight height bounds", len(odd), "shared edges", len(price(odd)))

# Encode constants by 0 and 1, literal i by 2*i+2 and its reversal
# by 2*i+3. The fourth variable allows an extra coordinate outside
# a displayed pattern. A profile is a bitset on the full 16 colors.
full = 2**16-1
literals = [0, full]
for i in range(4):
    f = sum(1 << x for x in range(16) if (x >> i) & 1)
    literals += [f, full ^ f]


def pattern(t):
    if min(t) < 2 or len({i//2 for i in t}) < 3:
        return None
    return tuple(a ^ (min(t) & 1) for a in sorted(t))


p, displays = {}, {}
for t in product(range(10), repeat=3):
    a, b, c = (literals[i] for i in t)
    u = (a & b & c) | (full ^ (a | b | c))
    p[t] = u
    if pattern(t) is not None:
        assert u.bit_count() == 4 and displays.setdefault(u, pattern(t)) == pattern(t)
assert len(displays) == len(set(displays.values())) == 16
for t, f in p.items():
    for u in displays:
        if f and (f & u) == f:
            assert f == u and pattern(t) == displays[u]


def profiles(lab, side):
    return [p[tuple(lab[j] for j in t)] for t in side]


lab = [2, 5, 4, 7, 6, 3]
for side, shown in [(even, (0, 2, 4)), (odd, (1, 3, 5))]:
    assert [t for t, m in zip(side, profiles(lab, side)) if m] == [shown]
    assert displays[sum(profiles(lab, side))] == (2, 4, 6)

# Only evaluate the odd representation if the even one is usable.
# Swapping the first pair of labels interchanges their roles.
usable = Counter()
for a, u, b, v, c, w in product(range(10), repeat=6):
    left = (p[a,b,c], p[a,v,w], p[u,b,w], p[u,v,c])
    color = left[0] | left[1] | left[2] | left[3]
    if color not in displays or any(x and x != color for x in left):
        continue
    right = (p[u,v,w], p[u,b,c], p[a,v,c], p[a,b,w])
    assert all(x == 0 or x == color for x in right)
    assert left.count(color) == right.count(color)
    usable[left.count(color)] += 1
print("labelings", 10**6, "usable by display multiplicity", dict(sorted(usable.items())))
# Three displays would force a common polarity (any two share a label).
# They use all six labels, so the fourth triple cannot be tight.
assert usable == {1: 8448, 2: 2304, 4: 192}

# Arithmetic test of the two path orientations. Heights below need only
# satisfy the endpoint and parity premises of the path estimate.
weights = [2, 11, 7, 5, 3]
start = (10, 10, 10)


def box(i, parity):
    return [tuple(2*i+b for b in bits) for bits in product(range(2), repeat=3)
            if sum(bits) % 2 == parity]


def height(t):
    x, y, z = t
    base_part = 10**40 * (x*y+z*z-y*z)
    if 10 in t:
        return base_part
    if x//2 == y//2 == z//2:
        return base_part + (weights[x//2] if x == y == z and x % 2 == 0 else 0)
    return base_part + ((3*x*y+5*x*z+7*y*z+x*y*z) % 23)-11


def delta(s, t):
    return sum((-1)**sum(b)*height(tuple((s, t)[v][i] for i, v in enumerate(b)))
               for b in product(range(2), repeat=3))


def link(i, j):
    return F(sum(delta(s, t) for s in box(i, 1) for t in box(j, 0)), 16)


def path(order):
    initial = [delta(start, a) for a in box(order[0], 0)]
    assert min(initial) >= -weights[order[0]]
    return sum(weights) + F(sum(initial), 4) + sum(link(i, j) for i, j in zip(order, order[1:]))


for i, j in combinations(range(len(weights)), 2):
    assert link(i, j)+link(j, i) == -F(weights[i]+weights[j], 4)
for i, m in enumerate(weights):
    for x in box(i, 0):
        assert delta(x, tuple(a ^ 1 for a in x)) == m
order = list(range(len(weights)))
f, g = path(order), path(order[::-1])
assert max(f, g) >= (F(3, 4)-F(1, len(order)))*sum(weights)
assert min(link(i, i+1) for i in order[:-1]) < 0
print("forward and reverse expected drops", f, g)

# A stand-alone test of the mean-error argument. One mixed entry carries
# the full global error budget. It need not satisfy the per-column test.
n = 4
cols = 2**(3*n)
size = n**3*cols
spike = size//1024
target_mass = observed_mass = leakage = covered = 0
for t in product(range(n), repeat=3):
    i, j, k = [v+b*n for b, v in enumerate(t)]
    col = [int(((x >> i) & 1) == ((x >> j) & 1) == ((x >> k) & 1)) for x in range(cols)]
    target_mass += sum(col)
    s = col.copy()
    if t == (0, 0, 0):
        assert not col[1]
        s[1] = spike
    mass = sum(s)
    bad = mass-sum(col)
    observed_mass += mass
    leakage += bad
    capture = 0
    if bad*16 <= mass:
        capture = sum(z for x, z in enumerate(s) if (x >> i) & 1 == (x >> j) & 1)
    assert 2*capture + 16*bad >= mass
    covered += capture
assert target_mass*4 == size and leakage == spike == 256
assert 2*covered >= observed_mass-16*leakage
assert 9*(covered-spike) >= size
for m in range(1, 513):
    light = sum(comb(m, i) for i in range(m//8+1))
    assert light*32**m <= 2**m * 27**m
    assert m**3 * 27**m <= 8000*32**m
print("spike", spike, "covered", covered, "bank sizes", m)
