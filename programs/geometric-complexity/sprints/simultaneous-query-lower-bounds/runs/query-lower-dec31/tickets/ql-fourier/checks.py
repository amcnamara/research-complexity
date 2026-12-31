"""Exact finite checks of the decoder identities. No data values or outside packages."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from random import Random


def signs(n):
    return product((-1, 1), repeat=n)


def rank(rows):
    """Integer row rank by proportional row subtraction."""
    basis = {}
    for row in rows:
        row = list(row)
        while any(row):
            pivot = next(i for i, v in enumerate(row) if v)
            if pivot not in basis:
                basis[pivot] = row
                break
            old = basis[pivot]
            row = [old[pivot]*v - row[pivot]*w for v, w in zip(row, old)]
            g = gcd(*row)
            if g:
                row = [v//g for v in row]
    return len(basis)


def moments(cube, columns):
    n = len(cube)
    coeff = [[sum(x[i]*v for x, v in zip(cube, f)) for i in range(len(cube[0]))]
             for f in columns]
    residual = [[n*v - sum(t*b for t, b in zip(x, a)) for x, v in zip(cube, f)]
                for a, f in zip(coeff, columns)]
    return rank(columns), rank(coeff), rank(columns) - rank(residual)


def adverse():
    cube = list(signs(4))
    for scale in (2, 10**6, 10**80):
        base = [scale*x[0]*x[1]*x[2] for x in cube]
        assert moments(cube, [base, base]) == (1, 0, 0)
        other = [v + x[0] for v, x in zip(base, cube)]
        assert moments(cube, [base, other]) == (2, 1, 1)
        assert moments(cube, [base, [scale*w+1 for w in other]]) == (2, 1, 0)
        mass = Q(sum(x[0]*w for x, w in zip(cube, other))**2,
                 len(cube)*sum(w*w for w in other))
        assert mass == Q(1, scale**2+1)
    for m in (4, 5, 8):
        cube = list(signs(m))
        point = [[int(sum(x) == m-2 and x[i] == -1) for x in cube] for i in range(m)]
        assert moments(cube, point) == (m, m, 0)
        # A dense invertible change of coordinates, I plus the all-ones matrix.
        assert moments(cube, [[w + s for w, s in zip(f, map(sum, zip(*point)))]
                              for f in point]) == (m, m, 0)
    print("epsilon scales 3, point and dense point lists 6")


def first_member(s):
    return (s & -s).bit_length()


def profile(s):
    return (s.bit_count(), first_member(s), first_member(s & (s-1)))


def edge(s):
    return s & (s-1), s or 1


def block_and_grid():
    m, q = 4, 10
    u = m + q
    n = 1 << (m-1)
    vertices = [(1, *[1 - 2*((s >> j) & 1) for j in range(m-1)]) for s in range(n)]
    # A chart table of sign probes in each old column plus old coordinate fallback.
    assert (n+m)*m <= m**3 and (n+m)*m+u*u-m*m <= u**3 and u**4 <= m**8
    for v in range(u**4):
        lo, hi = v % (m**4), v // (m**4)
        assert lo + m**4 * hi == v and hi < m**4
    one = (1,)*m
    rows = 0
    for s in range(n):
        toggled = s & (s-1)
        slot = s ^ toggled
        test = [int(i == s)-int(i == toggled)-int(i == slot)+int(i == 0)
                for i in range(n)]
        for y in signs(q):
            # Finite illustration of (3). This simple tag is not used for independence.
            strength = (11+s)*y[0]*y[1]
            weights = [int(i == s) + strength*t for i, t in enumerate(test)]
            assert sum(bool(w) for w in weights) <= 4
            old = tuple(sum(w*p[j] for w, p in zip(weights, vertices)) for j in range(m))
            assert old == vertices[s]
            for a in (-1, 1):
                word = tuple(a*t for t in old+y)
                # Numerators of answers on complementary bit queries, offset included.
                plus = tuple(1+v for v in word)
                minus = tuple(1-v for v in word)
                assert tuple((p-b)//2 for p, b in zip(plus, minus)) == word
                delta = [a*w for w in weights]
                nums_a = [d + int(i == 0) for i, d in enumerate(delta)]
                nums_b = [-d + int(i == 0) for i, d in enumerate(delta)]
                assert [l-r for l, r in zip(nums_a, nums_b)] == [2*d for d in delta]
                assert tuple(sum(w*p[j] for w, p in zip(nums_a, vertices))
                             for j in range(m)) == plus[:m]
                rows += 1
    assert rows == 2**u
    print("chart and signed difference words", rows, "old grid digit pairs", u**4)


def translated_tags():
    # Selected exact independence minors, not all subsets of the tag cube.
    q = 16
    n = 1 << q
    rng = Random(4703)
    words = [(1, *(1-2*((y >> j) & 1) for j in range(q))) for y in range(n)]
    tags = []
    for _ in range(2):
        values = [rng.randrange(-7, 8) for _ in range(n)]
        linear = [sum(v*w[i] for v, w in zip(values, words)) for i in range(q+1)]
        clean = [n*v-sum(a*b for a, b in zip(linear, w)) for v, w in zip(values, words)]
        for i in range(q+1):
            assert sum(v*w[i] for v, w in zip(clean, words)) == 0
        tags.append(clean)
    count = 0
    for fixed in (0, 5, 15):
        subset = list(range(fixed, n, 16))
        r = rank(words[i] for i in subset)
        assert r == q-3
        for j, shift in ((0, 1), (0, 0xC010), (1, 0), (1, 7123), (0, 0)):
            augmented = (words[i] + (tags[0][i], tags[j][i ^ shift]) for i in subset)
            assert rank(augmented) == r + (1 if j == shift == 0 else 2)
            count += 1
    print("tag restrictions including duplicate controls", count)


def simple_blocks():
    for r in range(1, 6):
        n = 1 << r
        m = 16*(r+1)**2*n
        for policy in ("tree", "matching"):
            rows = []
            for s, a, y in product(range(n), (-1, 1), (-1, 1)):
                p, q = edge(s) if policy == "tree" else (s & ~1, s | 1)
                b = m*y-a*s.bit_count()
                row = [0]*(n+r)
                row[s] += a
                row[q] += b
                row[p] -= b
                row[n+first_member(q ^ p)-1] -= b
                assert sum(bool(v) for v in row) == 3
                assert sum(row[:n]) == a
                assert sum(v*i.bit_count() for i, v in enumerate(row[:n])) == m*y
                for i in range(r):
                    assert row[n+i]+sum(v*((j >> i) & 1) for j, v in enumerate(row[:n])) == a*((s >> i) & 1)
                rows.append(row)
            assert rank(rows) == (n+r if policy == "tree" else n+1)
            if policy == "matching":
                ortho = []
                for s, a, y in product(range(n), (-1, 1), (-1, 1)):
                    ortho.append(tuple(t*int(s//2 == i) for t in (a,y) for i in range(n//2))
                                 +(a*(1-2*(s & 1)),))
                assert rank([x+list(z) for x, z in zip(rows, ortho)]) == n+1
                assert all(sum(a*b for a,b in zip(f,g)) == 0
                           for f, g in combinations(zip(*ortho), 2))
                assert sum(bool(v) for line in ortho for v in line) == 3*len(ortho)
    print("tree and matching ranks and coefficients, block sizes 3 through 7")

def add(*terms):
    return tuple(sum(row) for row in zip(*terms))


def scale(k, u):
    return tuple(k*x for x in u)


def marker(s):
    d = s.bit_count()
    return 1, d, d*d, d, first_member(s)


def marker_for_edge(s, i, tau, m):
    c = (0, 0, 0, 1, 0)
    q = s | (1 << i)
    p = s & ~(1 << i)
    diff = add(marker(q), scale(-1, marker(p)), scale(-1, c))
    return add(marker(s), scale(m*tau - s.bit_count(), diff))


def multiply_polys(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            out[i+j] += v*w
    return tuple(out)


def explicit_u():
    roots = [26**(9**i) for i in range(4)]
    u = (1,)
    for t in roots:
        u = multiply_polys(u, (-t, 1))
    assert len(u) == 5
    for t in roots:
        assert sum(v*t**i for i, v in enumerate(u)) == 0
    return lambda v: multiply_polys(u, v)


def forced_edges():
    # All incident edges and all signature collisions in small dimensions.
    count = 0
    for r in range(2, 10):
        n = 1 << r
        m = (1 << 20)*(r+1)**3*n
        for tau in (-1, 1):
            labels = {}
            for s in range(n):
                i = first_member(s or 1) - 1
                w = marker_for_edge(s, i, tau, m)
                assert labels.setdefault(w, profile(s)) == profile(s)
            assert len(labels) == len(set(labels.values()))
            for s, i in product(range(n), range(r)):
                w = marker_for_edge(s, i, tau, m)
                assert (w in labels) == (i+1 == first_member(s or 1))
                count += 1
    print("incident edges vs all available profiles", count)

    # Replay every sign word on a full 13-sign block using the actual integer injection.
    lift = explicit_u()
    r = 3
    n = 1 << r
    m = (1 << 20)*(r+1)**3*n
    vertices = [(1, *[(s >> i) & 1 for i in range(r)], *lift(marker(s))) for s in range(n)]
    axes = [(0, *[int(i == j) for j in range(r)], *lift((0,0,0,1,0))) for i in range(r)]
    words = 0
    for s, a, y in product(range(n), (-1, 1), signs(9)):
        p = scale(y[0], y)
        tau = p[1]
        i = first_member(s or 1)-1
        low, high = edge(s)
        w = marker_for_edge(s, i, tau, m)
        label = (0,)*(r+1) + add(p, scale(-a*y[0], lift(w)))
        v = add(scale(a, vertices[s]), scale(a*(m*tau-s.bit_count()),
                add(vertices[high], scale(-1, vertices[low]), scale(-1, axes[i]))),
                scale(y[0], label))
        assert v == (a, *[a*((s >> j) & 1) for j in range(r)], *y)
        words += 1
    print("full four-label words with integer injection", words)


def swap_coefficients():
    # A dense scalar combination of the actual decoder columns in (11).
    r = 8
    n = 1 << r
    m = (1 << 20)*(r+1)**3*n
    z = [0]*n
    c = [(-1)**i * (i+1) for i in range(r)]

    def increment(s):
        size, i, j = profile(s)
        return size**2 - i*j + 1

    for s in range(1, n):
        z[s] = z[s & (s-1)] + m*(c[first_member(s)-1] + increment(s)) + (s % 11)
    b = []
    for s in range(n):
        p, q = edge(s)
        b.append(z[q]-z[p]-m*c[first_member(s or 1)-1])
    # Here the helper cancels the large layer increment on each marker orientation.
    slices = 0
    for fixed in product((0, 1, 2), repeat=r//2):
        moving = [j for j, count in enumerate(fixed) if count == 1]
        values = {}
        for choices in signs(len(moving)):
            s = sum(3 << (2*j) for j, count in enumerate(fixed) if count == 2)
            s += sum((1 if sign == 1 else 2) << (2*j) for sign, j in zip(choices, moving))
            size = s.bit_count()
            avg = []
            for tau in (-1, 1):
                helper = -m*m*tau*increment(s or 1) + sum(profile(s))**2
                avg.append(z[s]+(m*tau-size)*b[s]+helper)
            approx = sum(m*d for j,d in enumerate(c) if s & (1 << j))
            t = s
            while t:
                approx += m*increment(t)
                t &= t-1
            approx += -size*m*increment(s or 1) + sum(profile(s))**2
            assert abs(sum(avg) - 2*approx) <= 2*20*r
            values[choices] = approx
        for deg in range(3, len(moving)+1):
            for inds in combinations(range(len(moving)), deg):
                total = 0
                for word, value in values.items():
                    for j in inds:
                        value *= word[j]
                    total += value
                assert total == 0
        slices += 1
    print("adjacent swap slices", slices)


if __name__ == "__main__":
    adverse()
    block_and_grid()
    translated_tags()
    simple_blocks()
    forced_edges()
    swap_coefficients()
