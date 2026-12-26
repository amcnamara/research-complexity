"""Enumerate first-overflow identities. Count raw length independently of merging."""

from collections import Counter
from functools import cache
from math import comb


def construct(n, functional):
    def edge(i, j):
        return 1 << (i*n+j)

    def rectangle(rows, holes):
        return sum(edge(i, j) for i in rows for j in holes)

    def lift(child, guard, sign=1):
        for c, p, z in child:
            assert not ((p | z) & guard)
            yield c*sign, p, z | guard

    def double(left, right):
        # First marked cell on each side, both in the same line.
        for i, x in enumerate(left):
            for j, y in enumerate(right):
                yield 1, x | y, sum(left[:i])+sum(right[:j])

    def recurse(rows, holes):
        k = len(holes)
        assert len(rows) == k+1
        if k == 0:
            yield 1, 0, 0
        elif k == 1:
            x, y = (edge(i, holes[0]) for i in rows)
            yield 1, 0, x
            yield 1, x, y
            yield 1, x | y, 0
        elif functional:
            left, right = holes[:k//2], holes[k//2:]

            def row(t, assigned_l, assigned_r):
                if len(assigned_l) > len(left):
                    yield from recurse(assigned_l, left)
                    return
                if len(assigned_r) > len(right):
                    yield from recurse(assigned_r, right)
                    return
                i = rows[t]
                yield -1, 0, rectangle([i], holes)
                yield from double([edge(i, j) for j in left], [edge(i, j) for j in right])
                yield from lift(row(t+1, assigned_l+[i], assigned_r), rectangle([i], right))
                yield from lift(row(t+1, assigned_l, assigned_r+[i]), rectangle([i], left))

            yield from row(0, [], [])
        else:
            a = (k+1)//2
            left, right = rows[:a], rows[a:]

            def column(t, banned_l, banned_r):
                if len(banned_r) == len(left):
                    yield from recurse(right, [j for j in holes if j not in banned_r])
                    return
                if len(banned_l) == len(right):
                    yield from recurse(left, [j for j in holes if j not in banned_l])
                    return
                j = holes[t]
                yield from double([edge(i, j) for i in left], [edge(i, j) for i in right])
                yield from lift(column(t+1, banned_l, banned_r+[j]), rectangle(right, [j]))
                yield from lift(column(t+1, banned_l+[j], banned_r), rectangle(left, [j]))
                yield from lift(column(t+1, banned_l+[j], banned_r+[j]), rectangle(rows, [j]), -1)

            yield from column(0, [], [])

    return recurse(list(range(n+1)), list(range(n)))


@cache
def branches(u, v, functional):
    # Leaves by terminating counter, first has priority on ties.
    if not u or not v:
        return (1, 0) if not u else (0, 1)
    children = [branches(u-1, v, functional), branches(u, v-1, functional)]
    if not functional:
        children.append(branches(u-1, v-1, False))
    return tuple(map(sum, zip(*children)))


@cache
def count(n, functional):
    if n < 2:
        return (1, 3)[n]
    a = (n+int(not functional))//2
    b = n+int(not functional)-a
    u, v = a+int(functional), b+int(functional)
    x, y = branches(u, v, functional)
    lam = 1 if functional else 2
    assert x+y == sum(comb(u, t)*comb(v, t)*lam**t for t in range(min(u, v)+1))
    nodes, remainder = divmod(x+y-1, lam)
    assert remainder == 0
    l, r = (a, b) if functional else (b-1, a-1)
    return nodes*(a*b+int(functional)) + x*count(l, functional)+y*count(r, functional)


def decode(n, c, p, z):
    # Recover the functional production using only the final mask.
    bits = (1 << n)-1
    pos = [(p >> (n*i)) & bits for i in range(n+1)]
    neg = [(z >> (n*i)) & bits for i in range(n+1)]

    def read(rows, start, k):
        full = ((1 << k)-1) << start
        if k == 1:
            i, j = rows
            assert c == 1
            w = tuple(t & full for t in (pos[i], pos[j], neg[i], neg[j]))
            return [(0, 0, full, 0), (full, 0, 0, full), (full, full, 0, 0)].index(w)
        a = k//2
        left = ((1 << a)-1) << start
        right = full ^ left
        touched = [i for i in rows if (pos[i] | neg[i]) & full]
        assert touched == rows[:len(touched)] and touched
        last = touched[-1]
        if pos[last] & left and pos[last] & right:
            assert c == 1 and (pos[last] & full).bit_count() == 2
            return ("pair", last, pos[last] & full)
        hints = set()
        sides = {}
        for i in touched:
            allowed = full & ~neg[i]
            if allowed:
                side = left if allowed & left else right
                assert allowed & side == allowed
                sides[i] = side
                if allowed != side or (pos[i] & full):
                    hints.add(side)
        assert len(hints) <= 1
        if not hints and last not in sides:
            assert c == -1
            return ("empty", last)
        side = next(iter(hints)) if hints else sides[last]
        selected = [i for i in touched if sides.get(i, side) == side]
        assert len(selected) == side.bit_count()+1 and selected[-1] == last
        assert len(touched)-len(selected) <= k-side.bit_count()
        return (side, selected, read(selected, start if side == left else start+a,
                                     side.bit_count()))
    return read(list(range(n+1)), 0, n)


def verify(n, functional):
    masks = Counter()
    rows = [((1 << n)-1) << (n*i) for i in range(n+1)]
    holes = [sum(1 << (n*i+j) for i in range(n+1)) for j in range(n)]
    raw = 0
    degree = 0
    for c, p, z in construct(n, functional):
        assert abs(c) == 1 and not p & z
        assert any(z & r == r for r in rows) or any((p & h).bit_count() >= 2
                                                      for h in holes+(rows if functional else []))
        if functional:
            assert (p, z) not in masks
            decode(n, c, p, z)
        masks[p, z] += c
        raw += 1
        degree = max(degree, (p | z).bit_count())
    assert raw == count(n, functional) and degree <= n*(n+1)
    support = sum(c != 0 for c in masks.values())
    mass = sum(map(abs, masks.values()))
    peak = max(map(abs, masks.values()))
    if functional:
        assert raw == support == mass and peak == 1
    if n <= 4:
        boards = [0]*(1 << (n*(n+1)))
        for (p, z), c in masks.items():
            free = (len(boards)-1) ^ (p | z)
            u = free
            while True:
                boards[u | p] += c
                if not u:
                    break
                u = (u-1) & free
        assert min(boards) == max(boards) == 1
    print("functional" if functional else "plain", n, raw, support, mass, peak, degree)


if __name__ == "__main__":
    print("model n raw support mass peak degree")
    for n in range(1, 8):
        for which in (True, False):
            verify(n, which)
    for n in (8, 16, 32, 64, 128, 256):
        print("n and raw length bit counts", n, *(count(n, w).bit_length() for w in (True, False)))
