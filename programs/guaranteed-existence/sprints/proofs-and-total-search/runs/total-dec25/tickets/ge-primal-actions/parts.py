"""Extend either single action by all internal permutations of named parts."""
from collections import Counter
from functools import cache
from itertools import product
from single import add, clean, empty, hit, mask, subsets, times, unit


def names(p):
    return frozenset().union(*p)


def split(p):
    n = len(names(p))
    assert len(p) > 1
    for j, block in enumerate(p):
        if len(block)*3 >= n:
            return (block,), p[:j]+p[j+1:]
    for j in range(1, len(p)):
        if len(names(p[:j]))*3 >= n:
            return p[:j], p[j:]
    raise AssertionError


def all_hits(rows, holes):
    cells = frozenset(product(rows, holes))
    return Counter({(p, cells-p): 1 for p in subsets(cells)
                    if {i for i, _ in p} == rows})


@cache
def row_core(r, parts):
    h = names(parts)
    assert len(r) > len(h) > 0
    if len(parts) == 1:
        return all_hits(r, h)
    lp, rp = split(parts)
    a, b = names(lp), names(rp)
    out = Counter()
    for s in subsets(r):
        groups = [(s, a, lp), (r-s, b, rp)]
        i = min((i for i in (0, 1) if len(groups[i][0]) > len(groups[i][1])),
                key=lambda i: (len(groups[i][0]), i))
        keep, _, sub = groups[i]
        rest, holes, _ = groups[1-i]
        f = times(row_core(keep, sub), empty(r-s, a))
        for row in rest:
            f = times(f, hit({row}, holes))
        add(out, f)
    return clean(out)


def row_action(r, parts):
    out = row_core(r, parts).copy()
    for s in subsets(r):
        if s:
            add(out, empty(s, names(parts)), (-1)**(len(s)+1))
    return clean(out)


@cache
def both(ap, bp, k):
    a, b = names(ap), names(bp)
    assert k and not a & b
    if len(ap) == len(bp) == 1:
        cells = frozenset(product(a | b, k))
        return Counter({(p, cells-p): 1 for p in subsets(cells)
                        if {j for i, j in p if i in a} == k
                        and {j for i, j in p if i in b} == k})
    if len(ap) == 1:
        return both(bp, ap, k)
    cp, fp = ap[:len(ap)//2], ap[len(ap)//2:]
    c = names(cp)
    out = Counter()
    for t in subsets(k):
        blocks = [(cp, t), (fp, k-t)]
        j = min((i for i in (0, 1) if blocks[i][1]),
                key=lambda i: (len(blocks[i][1]), i))
        keep, keys = blocks[j]
        rest, outside = blocks[1-j]
        f = times(both(keep, bp, keys), empty(c, k-t))
        for x in outside:
            f = times(times(f, hit(b, {x})), hit(names(rest), {x}))
        add(out, f)
    return clean(out)


@cache
def hole_action(parts, h):
    r = names(parts)
    assert len(r) > len(h)
    if not h:
        return unit.copy()
    if len(parts) == 1:
        cells = frozenset(product(r, h))
        return Counter({(p, cells-p): 1 for p in subsets(cells)})
    ap, bp = split(parts)
    a, b = names(ap), names(bp)
    out = Counter()
    for s in subsets(h):
        if s:
            add(out, both(ap, bp, s), (-1)**(len(s)+1))
        f = hole_action(ap, s) if len(a) > len(s) else hole_action(bp, h-s)
        f = times(f, times(empty(a, h-s), empty(b, s)))
        for j in s:
            f = times(f, hit(a, {j}))
        add(out, f)
    return clean(out)


def partition(n, b):
    return tuple(frozenset(range(i, min(n, i+b))) for i in range(0, n, b))


def swaps(f, size, axis, b):
    for k in range(size-1):
        if (k+1) % b == 0:
            continue
        def trans(w):
            return frozenset((i, j) if (i, j)[axis] not in (k, k+1)
                             else ((i, 2*k+1-j) if axis else (2*k+1-i, j))
                             for i, j in w)
        if any(f[trans(p), trans(z)] != c for (p, z), c in f.items()):
            return False
    return True


def check(f, m, n, b, axis):
    v = [0]*(1 << (m*n))
    for (p, z), c in f.items():
        assert type(c) is int and c and not p & z
        assert (len(p) > len({j for i, j in p})
                or any(all((i, j) in z for j in range(n)) for i in range(m)))
        x, y = mask(n, p), mask(n, z)
        u = y
        while u:
            v[x | u] += c*(-1)**u.bit_count()
            u = (u-1) & y
        v[x] += c
    assert v[0] == 1 and v.count(0) == len(v)-1
    assert swaps(f, m, 0, b if axis else m)
    assert swaps(f, n, 1, n if axis else b)
    print(m, n, 'full', ('rows', 'holes')[axis], 'support/mass',
          len(f), sum(map(abs, f.values())),
          'joint', swaps(f, (n, m)[axis], 1-axis, (n, m)[axis]))


if __name__ == "__main__":
    for m, n in ((4, 3), (5, 3), (6, 3), (5, 4)):
        check(row_action(frozenset(range(m)), partition(n, 2)), m, n, 2, 0)
        check(hole_action(partition(m, 2), frozenset(range(n))), m, n, 2, 1)
