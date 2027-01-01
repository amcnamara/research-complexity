"""Exact direct face checks for ridges.md and sections.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

checks = Counter()


def rank(rows):
    """Integer row reduction with primitive representatives."""
    basis = {}
    for row in rows:
        w = {i: value for i, value in enumerate(row) if value}
        while w:
            i = min(w)
            if i not in basis:
                basis[i] = w
                break
            b = basis[i]
            w = {j: b[i]*w.get(j, 0)-w[i]*b.get(j, 0) for j in w.keys() | b.keys()}
            divisor = gcd(*w.values())
            w = {j: v//divisor for j, v in w.items() if v}
    return len(basis)


def diff(x, y):
    return tuple(a-b for a, b in zip(x, y))


def base(r):
    k = 3*r
    edges = tuple(combinations(range(k), 2))
    scale = r*(r-1)
    units = [tuple(int(e == t)*scale for e in edges) for t in edges]
    mass = (2,) * len(edges)

    def mode(V):
        return tuple(2-r*((i in V)+(j in V))+scale*int(i in V and j in V)
                     for i, j in edges)

    def tight(masks, pins):
        slots = {p: A for p, A in zip(pins, masks)}
        U = set(pins)
        places = set(range(k))-U
        sets = [U]
        for j in places:
            sets.append(U | {j})
            for p, A in slots.items():
                if j in A:
                    sets.append((U-{p}) | {j})
        for i, j in combinations(places, 2):
            sets.append((U-{p for p, A in slots.items() if {i, j} <= A}) | {i, j})
        for A in masks:
            assert len(A) == r
            for V in sets:
                assert len(A & V) in (1, 2)
                checks['tight_counts'] += 1
        missing = [u for u, e in zip(units, edges) if all(not set(e) <= A for A in masks)]
        assert rank(missing+[mode(V) for V in sets]) == len(edges)-len(pins)
        checks['tight_ranks'] += 1
        if len(pins) < 2:
            return
        child = set(sorted(places)[:r])
        one = mode(U)
        zlist = [u for u, e in zip(units, edges)
                 if set(e) & U and all(not set(e) <= A for A in masks)]
        zero, other = zlist[:2]
        ties = [diff(zero, other), diff(zero, tuple(2*t for t in other))]
        for V in sets:
            assert len(V & child) <= 2
            ties.append(diff(mode(V), zero if V & child else one))
        for u in missing:
            value = sum(u[i] for i, e in enumerate(edges) if set(e) <= child)
            assert value in (0, scale)
            ties.append(diff(u, one if value else zero))
        assert rank(ties) == len(edges)-len(pins)-1
        checks['child_ranks'] += 1

    A = set(range(r))
    tight([A], [0])
    for overlap in range(r):
        B = set(range(overlap)) | set(range(r, 2*r-overlap))
        tight([A, B], [r-1, r])
        H, G, J = [], [], []
        for e, u in zip(edges, units):
            a, b = set(e) <= A, set(e) <= B
            if a == b:
                H.append(u if a else diff(mass, u))
            else:
                G.append(u if a else diff(mass, u))
                J.append(diff(u, diff(mass, u)))
        ties = [diff(t, H[0]) for t in H] + [diff(t, G[0]) for t in G]
        assert rank(ties) == len(edges)-2
        assert rank(ties+J) == len(edges)-1
        checks['pair_switch_ranks'] += 2

    for l in range(3, r+1):
        rest = list(range(l, k))
        masks = [{p} | {rest[(p*i+i+p) % len(rest)] for i in range(r-1)}
                 for p in range(l)]
        for mask in masks:
            for label in rest:
                if len(mask) == r:
                    break
                mask.add(label)
        tight(masks, list(range(l)))


for size in (5, 6, 7):
    base(size)


def section(scale, u, v):
    # Two independent nonnegative splits of the same facet slack.
    return tuple(scale*t for t in (u, 1-u, v, 1-v))


laws = tuple(product((F(0), F(1, 3), F(1)), repeat=2))
# At r=2 use the full outer box [-1,0]^15 and inner half-box.
# The pure anchor is the first pair. Check every other pair and every mode 01
# selection tight at the anchor. A free nonnegative recession coordinate
# has no place in the forced four coordinates.
for word in product((0, 1), repeat=6):
    if not (word[0] or word[1]):
        continue
    for i, j in list(combinations(range(6), 2))[1:]:
        L = int(not (word[i] or word[j]))
        eps = F(1, 64)
        for t in (F(0), F(1, 16), F(1, 4)-eps*L):
            for u, v in product(laws, repeat=2):
                s, x = section(t+eps*L, *u), section(t, *v)
                assert min(s+x) >= 0 and t <= F(1, 2)
                assert all(sum(s[p:p+2])-sum(x[q:q+2]) == eps*L
                           for p, q in product((0, 2), repeat=2))
                checks['section_pairs'] += 1
        for bits in product((0, 1), repeat=4):
            forces = (bits[0] and bits[1]) or (bits[2] and bits[3])
            possible = any(all(not flag or value == 0
                               for flag, value in zip(bits, section(eps*L, *u)))
                           for u in laws)
            assert possible == (L == 0 or not forces)
            checks['trace_tests'] += 1

print(dict(checks))
