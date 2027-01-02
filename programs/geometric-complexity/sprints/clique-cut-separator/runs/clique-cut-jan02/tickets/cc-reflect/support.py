"""Replays for active supports, polynomial ranks, prefix sharing and scale."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def rank(columns):
    echelon = {}
    for vec in columns:
        v = list(map(Q, vec))
        for i in sorted(echelon):
            if v[i]:
                v = [a-v[i]*b for a, b in zip(v, echelon[i])]
        for i, value in enumerate(v):
            if value:
                echelon[i] = [x/value for x in v]
                break
    return len(echelon)


def signs(z, h):
    ans = [1]
    for i in range(0, len(z), h):
        ans.append(ans[-1] * (1-2*prod(z[i:i+h])))
    return ans


def low(points, h):
    return [tuple(prod(z[k] for k in J) for z in points)
            for i in range(h) for J in combinations(range(len(points[0])), i)]


def groups(h, m, b):
    # One display bit per variable. Other copies add nonnegative affine terms.
    cube = list(product(range(2), repeat=m*h))
    p = {z: signs(z, h) for z in cube}
    rows = [z for z in cube if p[z][-1] == -1]
    cols = [z for z in cube if p[z][-1] == 1]
    for side in (rows, cols):
        base = low(side, h)
        assert rank(base) == len(base)
    ends = [*range(0, m, b), m]
    q = len(ends)-2
    old = low(rows, h)
    extras = [tuple(p[x][k] for x in rows) for k in ends[1:-1]]
    assert rank(old+extras) == len(old)+q
    masks = [(i*h, min(i+b,m)*h) for i in range(0, m, b)]
    seen = {}
    for c in cols:
        cols_at_c = []
        for l, r in masks:
            tag = l, c[l:r], p[c][l//h]
            if tag not in seen:
                delta = [(p[x][l//h]*p[c][l//h]-p[x][r//h]*p[c][r//h])//2
                         for x in rows]
                dist = [sum(a != b for a, b in zip(x[l:r], c[l:r])) for x in rows]
                assert all(abs(v) <= u for u, v in zip(dist, delta))
                seen[tag] = dist, delta
            cols_at_c.append(seen[tag])
        for i, x in enumerate(rows):
            d = sum(z[0][i] for z in cols_at_c)
            delta = sum(z[1][i] for z in cols_at_c)
            assert delta == 1 and d == sum(a != b for a, b in zip(x, c))
        # Active components for a shift far below the unit distance.
        if c in (cols[0], cols[-1]):
            for scale in (1, 2**193):
                terms = [tuple(scale*u-v for u, v in zip(dist, delta))
                         for dist, delta in cols_at_c]
                assert rank(old+terms) == len(old)+q
    assert len(seen) <= (q+1) * 2**(h*b+1)
    return len(rows)*len(cols), len(seen), q


def reflection(x):
    tail = 0
    for i, b in enumerate(reversed(x)):
        tail = (2*b-1)*(2**i+tail)
    return tail


def fields():
    # Supplied coefficients with leading and internal zeros. Test two
    # adjacent copies, complements and a constant gap crossing field boundaries.
    points = list(product(range(2), repeat=5))
    words = []
    for x in points:
        out = []
        for j in range(5):
            out += [0, 1, 1]
            for k in range(5):
                block = [((j+2*k+1) >> i) % 2 * (x[k] ^ ((j+k) % 2)) for i in range(4)]
                out += 2*block
        words.append(out)
    base = low(points, 2)
    assert rank(base + [[reflection(x) for x in words]]) == len(base)
    quad = low(points, 3)
    for j in range(len(words[0])):
        f = [reflection(x[j:]) for x in words]
        paid = [x[j]*reflection(x[j+1:]) for x in words]
        assert rank(quad + [f, paid]) == len(quad)
    assert rank(quad + [[reflection(x)**2 for x in words]]) == len(quad)
    # Without duplication even the location need not be quadratic.
    assert rank(quad + [[reflection(x) for x in points]]) == len(quad)+1
    return len(words[0])


def circuits():
    # Vanishing combinations of two independent pairs and one redundant ray.
    residuals = [(1,0), (-1,1), (0,-1), (-1,0), (0,1), (0,0)]
    readings = [1,2,-5,0,6,1]
    candidates = set()
    for vec in product(range(3), repeat=len(residuals)):
        if sum(a*b for a,b in zip(vec, readings)) >= 0:
            continue
        if any(sum(a*b for a,b in zip(vec, row)) for row in zip(*residuals)):
            continue
        candidates.add(frozenset(i for i,c in enumerate(vec) if c))
    minimal = [s for s in candidates if not any(t < s for t in candidates)]
    assert minimal == [frozenset((0,1,2))]
    assert rank([residuals[i] for i in minimal[0]]) == 2
    return len(candidates)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print("Group checks (pairs, products used, excess dimension)")
    for h, m, b in ((2, 4, 1), (2, 4, 2), (2, 4, 3), (2, 4, 4)):
        print((h, m, b), groups(h, m, b))
    print("Paired suffixes", fields())
    print("Negative supports (one minimal)", circuits())
