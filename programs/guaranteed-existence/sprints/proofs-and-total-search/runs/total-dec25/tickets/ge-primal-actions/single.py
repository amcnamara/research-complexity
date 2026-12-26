"""One-axis invariant integer certificates on ordinary Boolean pigeonhole boards."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb


def subsets(s):
    for i in range(len(s)+1):
        for t in combinations(sorted(s), i):
            yield frozenset(t)


def add(out, terms, weight=1):
    for w, c in terms.items():
        out[w] += c*weight


def clean(f):
    return Counter({e: c for e, c in f.items() if c})


def times(f, g):
    result = Counter()
    for (a, b), c in f.items():
        for (x, y), w in g.items():
            if not (a & y or b & x):
                result[a | x, b | y] += c*w
    return clean(result)


nil = frozenset()
unit = Counter({(nil, nil): 1})


def empty(rows, holes):
    return Counter({(nil, frozenset(product(rows, holes))): 1})


def hit(rows, holes):
    f = unit.copy()
    add(f, empty(rows, holes), -1)
    return clean(f)


def halves(s):
    a = frozenset(sorted(s)[:len(s)//2])
    return a, s-a


@cache
def occupied(r, h):
    """Expand all rows nonempty on h by collisions. Only holes ordered."""
    assert len(r) > len(h) > 0
    if len(h) == 1:
        return Counter({(frozenset(product(r, h)), nil): 1})
    a, b = halves(h)
    result = Counter()
    for left in subsets(r):
        right = r-left
        groups = ((left, a), (right, b))
        # Row names cannot break the tie. Hole side breaks it.
        side = min((j for j in range(2) if len(groups[j][0]) > len(groups[j][1])),
                   key=lambda j: (len(groups[j][0]), j))
        f = occupied(*groups[side])
        f = times(f, empty(right, a))
        others, part = groups[1-side]
        for i in others:
            f = times(f, hit({i}, part))
        add(result, f)
    return clean(result)


def by_rows(r, h):
    f = occupied(r, h).copy()
    for t in subsets(r):
        if t:
            add(f, empty(t, h), (-1)**(len(t)+1))
    return clean(f)


@cache
def mixed(a, b, k):
    """Every hole in k is hit from both sides. Only rows ordered."""
    assert a and b and k and not (a & b)
    if len(a) == len(b) == 1:
        return Counter({(frozenset(product(a | b, k)), nil): 1})
    if len(a) == 1:
        return mixed(b, a, k)
    c, d = halves(a)
    result = Counter()
    for left in subsets(k):
        right = k-left
        groups = ((c, left), (d, right))
        side = min((j for j in range(2) if groups[j][1]),
                   key=lambda j: (len(groups[j][1]), j))
        kept, chosen = groups[side]
        f = times(mixed(kept, b, chosen), empty(c, right))
        rest, dropped = groups[1-side]
        for j in dropped:
            f = times(times(f, hit(rest, {j})), hit(b, {j}))
        add(result, f)
    return clean(result)


@cache
def by_holes(r, h):
    assert len(r) > len(h)
    if not h:
        return unit  # A local empty row. On lifting every other cell is forbidden.
    a, b = halves(r)
    out = Counter()
    for s in subsets(h):
        if s:
            add(out, mixed(a, b, s), (-1)**(len(s)+1))
        # In the remaining sum the exact set occupied by a is s,
        # and every hole in s is empty in b.
        t = h-s
        f = by_holes(a, s) if len(a) > len(s) else by_holes(b, t)
        f = times(times(f, empty(a, t)), empty(b, s))
        for j in s:
            f = times(f, hit(a, {j}))
        add(out, f)
    return clean(out)


def mask(n, edges):
    return sum(1 << (i*n+j) for i, j in edges)


def check(f, m, n, axis):
    # Check legal sources including all empty-row literals and inversions.
    both = [True, True]
    freq = Counter()
    for (p, z), c in f.items():
        assert type(c) is int and c and not p & z
        assert all(0 <= i < m and 0 <= j < n for i, j in p | z)
        assert len({j for i, j in p}) < len(p) or any(
            all((i, j) in z for j in range(n)) for i in range(m))
        freq[len(p)+len(z)] += 1
        for d, size in enumerate((m, n)):
            if not both[d]:
                continue
            for k in range(size-1):
                def trans(e):
                    return frozenset((i, j) if (i, j)[d] not in (k, k+1)
                                     else ((2*k+1-i, j) if d == 0 else (i, 2*k+1-j))
                                     for i, j in e)
                if f[trans(p), trans(z)] != c:
                    both[d] = False
                    break
    assert both[axis]
    # Equality of the unique multilinear polynomials.
    if n*m <= 20:
        poly = [0]*(1 << (n*m))
        for (p, z), c in f.items():
            x, y = mask(n, p), mask(n, z)
            u = y
            while u:
                poly[x | u] += c*(-1)**u.bit_count()
                u = (u-1) & y
            poly[x] += c
        assert poly[0] == 1 and poly.count(0) == len(poly)-1
    print("rows" if axis == 0 else "holes", m, n, "support/mass/max/degree",
          len(f), sum(map(abs, f.values())), max(map(abs, f.values())), max(freq),
          "invariant", both)


def ceil_log(v):
    return (v-1).bit_length()


@cache
def row_count(r, h):
    if h == 1:
        return 1
    a = h//2
    total = 0
    for l in range(r+1):
        s, t = min(((l, a, 0), (r-l, h-a, 1)),
                   key=lambda u: (u[0] <= u[1], u[0], u[2]))[:2]
        assert s > t
        if 2*s > r:
            assert r-s <= h
        total += comb(r, l)*2**(r-s)*row_count(s, t)
    return total


@cache
def mixed_count(a, b, k):
    if a == b == 1:
        return 1
    if a == 1:
        return mixed_count(b, a, k)
    c = a//2
    total = 0
    for l in range(k+1):
        u, w = (c, l) if l and (l <= k-l or l == k) else (a-c, k-l)
        total += comb(k, l) * 4**(k-w) * mixed_count(u, b, w)
    assert total <= 2**(6*k + 2*ceil_log(a) + 2*ceil_log(b))
    return total


@cache
def hole_count(r, h):
    if h == 0:
        return 1
    a = r//2
    total = 0
    for s in range(h+1):
        f = hole_count(a, s) if a > s else hole_count(r-a, h-s)
        total += comb(h, s)*(f*2**s + (mixed_count(a, r-a, s) if s else 0))
    return total


if __name__ == "__main__":
    for n in range(1, 5):
        for m in sorted({n+1, 2*n}):
            if m*n > 20:
                continue
            for side, make in enumerate((by_rows, by_holes)):
                f = make(frozenset(range(m)), frozenset(range(n)))
                check(f, m, n, side)
                pre = row_count(m, n)+2**m-1 if side == 0 else hole_count(m, n)
                assert sum(map(abs, f.values())) <= pre
    for n in range(1, 65):
        for m in (n+1, 2*n):
            assert row_count(m, n) <= 2**(5*m+36*m)
            assert hole_count(m, n) <= 2**(18*m)
            if n in (8, 16, 32, 64):
                print("unmerged bits", m, n, (row_count(m, n)+2**m-1).bit_length(),
                      hole_count(m, n).bit_length())
