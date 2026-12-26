"""Exact checks of the component cap majorant. No input data or optimizer."""
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb


def subsets(a, size):
    for s in combinations(sorted(a), size):
        yield frozenset(s)


def canonical(rows):
    # Any isomorphism preserves degrees. Try all orders within equal degrees.
    blocks = [tuple(i for i, r in enumerate(rows) if len(r) == d)
              for d in range(len(rows))]
    best = min(product(*map(permutations, blocks)),
               key=lambda bs: code(rows, sum(bs, ())))
    p = sum(best, ())
    return tuple(frozenset(j for j, b in enumerate(p) if b in rows[a])
                 for a in p)


def code(rows, p):
    return tuple(b in rows[a] for a, b in combinations(p, 2))


def extend(reps, n):
    new = set()
    for rows in reps:
        for hits in range(1 << n):
            win = frozenset(i for i in range(n) if hits >> i & 1)
            child = tuple(r if i in win else r | {n}
                          for i, r in enumerate(rows)) + (win,)
            new.add(canonical(child))
    return new


def components(rows, a):
    reach = {i: {i} | (rows[i] & a) for i in a}
    for j in a:
        for r in reach.values():
            if j in r:
                r.update(reach[j])
    return {frozenset(j for j in r if i in reach[j])
            for i, r in reach.items()}


def strong(rows, a):
    return len(components(rows, a)) == 1


@cache
def extension_share(internal, mask):
    # Internal vertices in mask beat the missing vertex.
    if not mask:
        return Fraction(0)
    t = len(internal)
    if len(mask) == t:
        return Fraction(1)
    star = frozenset(range(t))
    larger = tuple(r | {t} if i in mask else r
                   for i, r in enumerate(internal)) + (star - mask,)
    assert strong(larger, star | {t})
    count = sum(strong(larger, a) for a in subsets(star | {t}, t))
    assert count >= 2
    return Fraction(1, count)


@cache
def base(internal, mask):
    # Evaluate the expanded subset formula and check the direct interpretation.
    value = Fraction()
    for r in range(1, len(mask) + 1):
        for a in subsets(mask, r):
            for j in range(1, r + 1):
                value += (-1)**(r - j) * sum(
                    extension_share(internal, b) for b in subsets(a, j))
    assert value == extension_share(internal, mask)
    return value


@cache
def penalty(count, wins):
    # Integrate all colorings exactly, with bit positions indexing outsiders.
    result = Fraction()
    for colors in product(range(3), repeat=count):
        bins = [sum(1 << j for j, c in enumerate(colors) if c == i)
                for i in (1, 2)]
        x, y = (sum((w & a) == a for w in wins) for a in bins)
        if x < len(wins) and y < len(wins):
            h = count - colors.count(0)
            result += Fraction(x*y, 2**h * (count+1) * comb(count, h))
    return result


def verify(rows):
    n = len(rows)
    whole = frozenset(range(n))
    parts = components(rows, whole)
    top, = [s for s in parts if all(whole - s <= rows[i] for i in s)]
    for k in range(4, n+1):
        t = k-1
        b = Fraction(int(len(top) < t))
        d = Fraction()
        for s in subsets(whole, t):
            if not strong(rows, s):
                continue
            inside = sorted(s)
            outside = sorted(whole - s)
            internal = tuple(frozenset(j for j, v in enumerate(inside)
                                       if v in rows[i]) for i in inside)
            mask = frozenset(j for j, i in enumerate(inside)
                             if whole - s <= rows[i])
            b += base(internal, mask)
            wins = tuple(sorted(sum(1 << j for j, v in enumerate(outside)
                                    if v in rows[i]) for i in inside))
            d += penalty(len(outside), wins)
        factor = 2*(4*t+3)*(4*t+4)*(4*t+5)
        assert b >= 0 and d >= 0 and b + factor*d >= 1
        if len(top) <= k:
            assert b == 1
        else:
            assert factor*d >= 1
        if max(map(len, parts)) <= k:
            assert d == 0


def main():
    reps = {()}
    for n in range(1, 8):
        reps = extend(reps, n-1)
        assert len(reps) == (1, 1, 2, 4, 12, 56, 456)[n-1]
        if n >= 4:
            for rows in reps:
                verify(rows)
            print(n, len(reps), 'classes, all caps passed')
    # Check the separate large-indegree arithmetic outside small enumeration.
    for t in range(3, 24):
        for delta in range(4*t, 300):
            b = (delta+2)//2
            r = b-t+2
            c = r+delta-1
            assert 216*b*r*(r-1) >= 2*(c-1)*c*(c+1)
            assert comb(b, t-2) >= b


if __name__ == '__main__':
    main()
