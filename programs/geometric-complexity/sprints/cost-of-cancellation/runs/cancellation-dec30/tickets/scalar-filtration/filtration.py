"""Small exact cubical matching controls for the scalar filtration."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def subsets(items):
    for k in range(1, len(items) + 1):
        yield from combinations(items, k)


def barcode(cells):
    """Standard boundary reduction over F2. Discard simultaneous birth and death."""
    cells = sorted(cells, key=lambda item: item[:2])
    index, pivots, births, bars = {}, {}, {}, Counter()
    for j, (t, dim, cell, facets) in enumerate(cells):
        index[cell] = j
        col = sum(1 << index[x] for x in facets)
        while col and (i := col.bit_length() - 1) in pivots:
            col ^= pivots[i]
        if col:
            pivots[i] = col
            degree, birth = births.pop(i)
            assert degree == dim - 1 and birth <= t
            if birth < t:
                bars[degree, birth, t] += 1
        else:
            births[j] = dim, t
    for degree, birth in births.values():
        bars[degree, birth, None] += 1
    return bars


def nerve(k):
    # The price for vertex v is 2v-1. Its slack equals L1 distance on the cube.
    V = list(product((0, 1), repeat=k))
    grid = list(product((0, Q(1, 2), 1), repeat=k))

    def distance(v, x):
        return sum(abs(a - b) for a, b in zip(v, x))

    cells = []
    for S in subsets(V):
        # Grid witnesses give upper bounds. Uniform mixtures of any sublist
        # give lower bounds since mean slack is affine and minimized at a corner.
        upper = min(max(distance(v, x) for v in S) for x in grid)
        lower = max(Q(min(sum(distance(v, x) for v in T) for x in V), len(T))
                    for T in subsets(S))
        assert lower == upper, (S, lower, upper)
        facets = list(combinations(S, len(S) - 1)) if len(S) > 1 else []
        cells.append((upper, len(S) - 1, S, facets))
    return cells


def faces(k):
    return list(product((-1, 0, 1), repeat=k))  # -1 is a free coordinate


def center(f):
    return tuple(Q(1, 2) if a < 0 else a for a in f)


def corners(f):
    return product(*[(0, 1) if a < 0 else (a,) for a in f])


def boundary(f):
    return [f[:i] + (a,) + f[i + 1:]
            for i, v in enumerate(f) if v == -1 for a in (0, 1)]


def support(u):
    return sum(max(0, a) for a in u)


def dot(u, x):
    return sum(a * b for a, b in zip(u, x))


def tilts(k, grade):
    """Test the two slacks on their own faces and all other face centers."""
    F = faces(k)
    w = tuple(2**i for i in range(k))
    base = (k + 1) * 2**k
    top = (-1,) * k
    h = max(grade(f) for f in F if f != top)
    # Outside vertices are already separated by one for the cube normals.
    time = {f: Q(1, 8*(k+1)*base**(1+h-grade(f))) if -1 in f else 0
            for f in F if f != top}
    prices = []
    cells = []
    for f in F:
        if f == top:
            continue
        n = tuple(0 if a == -1 else 2*a-1 for a in f)
        cells.append((time[f], f.count(-1), f, boundary(f)))
        assert all(time[g] < time[f] for g in boundary(f))
        if -1 not in f:
            prices.append(n)
            continue
        for sign in (1, -1):
            direction = tuple(sign*a for a in w)
            local = max(dot(direction, v) for v in corners(f))
            scale = Q(time[f], local - dot(direction, center(f)))
            M = min(1 - a*scale*b for a, b in zip(n, direction) if a)
            u = tuple(M*a + scale*b for a, b in zip(n, direction))
            assert Q(1, 2) <= M <= Q(3, 2)
            assert support(u) == M*support(n) + scale*local
            assert support(u) - dot(u, center(f)) == time[f]
            for v in corners(f):
                assert support(u) - dot(u, v) == scale*(local - dot(direction, v))
            prices.append(u)
    for u in prices:
        assert max(map(abs, u)) == 1 and all(u)
    assert min(support(u) - dot(u, center(top)) for u in prices) > max(time.values())
    # Its exact time is immaterial. Give the top cell a later grade.
    cells.append((k+1, k, top, boundary(top)))
    for g in time:
        assert min(support(u) - dot(u, center(g)) for u in prices) == time[g]
    bars = barcode(cells)
    assert 2*bars.total() == 3**k + 1
    return len(prices)


def ranks(cells, equal_only):
    """Boundary ranks by degree. Optionally keep only the within-grade blocks."""
    index = {c: (i, t) for i, (t, _, c, _) in enumerate(cells)}
    pivots, result = {}, Counter()
    for t, degree, _, facets in cells:
        col = sum(1 << index[x][0] for x in facets
                  if not equal_only or t == index[x][1])
        while col:
            i = col.bit_length() - 1
            if i not in pivots:
                pivots[i] = col
                result[degree] += 1
                break
            col ^= pivots[i]
    return result


def tied_axes(k):
    # The axis label (i,b) exposes x_i=b. The symbol None is the zero price.
    axes = list(product(range(k), (0, 1)))
    menus = [*subsets(axes), (*axes, axes[0]), (*axes, None)]
    for menu in menus:
        pairs = {i for i in range(k) if (i, 0) in menu and (i, 1) in menu}
        direct = []
        for S in subsets(range(len(menu))):
            tags = {menu[j] for j in S}
            opposite = any((i, 0) in tags and (i, 1) in tags for i in pairs)
            facets = list(combinations(S, len(S) - 1)) if len(S) > 1 else []
            direct.append((Q(int(opposite), 2), len(S) - 1, S, facets))
        cells = []
        for f in faces(k):
            if None in menu or any((i, x) in menu for i, x in enumerate(f)):
                grade = 0
            elif any(f[i] == -1 for i in pairs):
                grade = Q(1, 2)
            else:
                grade = 1
            cells.append((grade, f.count(-1), f, boundary(f)))
        bars = barcode(direct)
        assert bars == barcode(cells)
        full, tied = ranks(cells, False), ranks(cells, True)
        assert 2*bars.total() - 1 == 3**k - 2*tied.total()
        deaths = Counter()
        for (degree, _, end), count in bars.items():
            if end is not None:
                deaths[degree + 1] += count
        assert full - tied == deaths
    return len(menus)


def cancellation():
    # The first two prices gain from the shared vertical interval, the third
    # conflicts with them on the horizontal target.
    W = [(1, 1), (1, -1), (-1, 0)]

    def gap(f, lam):
        return sum(a*f(w) for a, w in zip(lam, W)) - f(
            tuple(dot(lam, coord) for coord in zip(*W)))

    tests = 0
    for s in (Q(0), Q(1, 8), Q(1), Q(2), Q(16)):
        def P(w):
            return max(0, w[0])

        def H(w):
            return s * max(0, w[1])

        def R(w):
            return P(w) + H(w)

        gaps = []
        for i in range(17):
            for j in range(17 - i):
                lam = Q(i, 16), Q(j, 16), Q(16-i-j, 16)
                a, b, c = (gap(f, lam) for f in (P, H, R))
                assert a == c - b == min(lam[2], 1-lam[2])
                assert b == s*min(lam[0], lam[1])
                gaps.append((a, b, c))
                tests += 1
        assert tuple(map(max, zip(*gaps))) == (Q(1, 2), s/2, max(s/2, Q(1, 2)+s/4))
    return tests


if __name__ == "__main__":
    print("common mixture checks", cancellation())
    for k in (1, 2, 3):
        print("tied axis menus", k, tied_axes(k))
        direct = nerve(k)
        cellular = [(Q(f.count(-1), 2), f.count(-1), f, boundary(f)) for f in faces(k)]
        bars = barcode(direct)
        assert bars == barcode(cellular)
        assert 2*bars.total() == 3**k + 1
        print("dimension, simplices, faces, bars", k, len(direct), len(cellular), bars.total())
    for k in (1, 2, 3, 4):
        # The second order can put a square before an unrelated edge.
        def order(f):
            return sum(3**i for i, a in enumerate(f) if a < 0)
        distinct = sorted({order(f) for f in faces(k)})
        for grade in (lambda f: f.count(-1), lambda f: distinct.index(order(f))):
            count = tilts(k, grade)
            assert count == 2*3**k-2**k-2
        print("tilted cube, two orders, prices each", k, count)
