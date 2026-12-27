"""Finite truth-table checks for the two directions, with no circuit search."""

from functools import lru_cache
from itertools import product


def words(n):
    return range(1 << n)


def full(n):
    return (1 << (1 << n)) - 1


def table(n, test):
    return sum(1 << x for x in words(n) if test(x))


def value(u, x):
    return (u >> x) & 1


def dual(n, u):
    return table(n, lambda x: not value(u, x ^ ((1 << n)-1)))


@lru_cache(None)
def tables(n):
    if not n:
        return (0, 1)
    return tuple(u | (v << (1 << (n-1))) for u, v in product(tables(n-1), repeat=2)
                 if not u & ~v)


@lru_cache(None)
def closure(n, u, budget):
    # Exact semantic condition J. Use direct support enumeration.
    accepted = [x for x in words(n) if x.bit_count() <= budget and value(u, x)]
    return table(n, lambda x: any(not s & ~x for s in accepted))


def forward():
    valid = rejected = point_count = 0
    for r in (3, 4):
        t = (r+1)//2
        monotone = set(tables(r))
        p, q = 1 << r, 2 << r
        low = table(r, lambda w: w.bit_count() < t)
        for a, b in product(monotone, repeat=2):
            if a & ~b:
                continue
            switch = a | (b & low)
            u = table(r+2, lambda z: z & q and (z & p or value(b, z % p)))
            v = table(r+2, lambda z: z & p and (z & q or not value(a, p-1-z % p)))
            # A disjoint pair of short sets exists iff one word enables
            # the left and its complement the right. Check both directions.
            left = closure(r+2, u, t)
            right = closure(r+2, v, r-t+1)
            intersection = not (left & ~dual(r+2, right))
            assert intersection == (switch in monotone)
            if not intersection:
                rejected += 1
                continue
            valid += 1
            for x in words(r):
                tagged = x | (p*value(a, x)) | (q*value(b, x))
                y = tagged ^ (4*p-1)
                assert value(left, tagged) == value(switch, x) == 1-value(right, y)
                point_count += 1
    print("ordered branches", valid, "total,", rejected, "falling,", point_count, "code points")


@lru_cache(None)
def prune(m, u, a, h):
    if h == 0:
        out = u
    else:
        prev = prune(m, u, a, h-1)
        out = u & table(m, lambda z: sum(value(prev, z & ~(1 << i))
                                         for i in range(m)) >= m-a)
    short = closure(m, u, a)
    assert not short & ~out and not out & ~u
    assert not (short ^ out) & table(m, lambda x: x.bit_count() <= a+h)
    assert out in tables(m)
    return out


def reverse():
    pairs = splits = strict = 0
    for m in range(1, 5):
        monotone = set(tables(m))
        mirrored = {v: dual(m, v) for v in monotone}
        for a in range(m):
            for b in range(m-a):
                d = m-1-a-b
                for u, v in product(monotone, repeat=2):
                    left = closure(m, u, a)
                    top = mirrored[closure(m, v, b)]
                    if left & ~top:
                        continue
                    pairs += 1
                    for h in range(d+1):
                        k = d-h
                        floor = mirrored[prune(m, v, b, k)]
                        upper = prune(m, u, a, h)
                        low = table(m, lambda z: z.bit_count() <= a+h)
                        switched = floor | (upper & low)
                        assert switched in monotone
                        assert not left & ~switched and not switched & ~top
                        strict += int(switched != floor and switched != (floor | upper))
                        splits += 1
    print("intersecting pairs and budgets", pairs, "splits", splits,
          "using both branches", strict, "prune states", prune.cache_info().currsize)


def projection():
    points = oncode = edges = 0
    for n, m in product(range(4), range(1, 5)):
        q = n+1
        r = q*m + n
        if 2*r > 16:
            continue
        for t in range(1, m+1):
            ones = ((1 << (r-q*t))-1) << r
            zero = (((1 << (q*t))-1) << (2*r-q*t))
            blocks = [((1 << q)-1) << (n+q*i) for i in range(m)]
            decoded = []
            for y in words(2*r):
                hi = y.bit_count() >= r
                z = 0
                for i, group in enumerate(blocks):
                    lo = (group | ones) & ~y == 0
                    up = bool((group | zero) & y)
                    z |= int(lo or (hi and up)) << i
                assert (z.bit_count() >= t) == hi
                decoded.append(z)
                points += 1
                for j in range(2*r):
                    if y >> j & 1:
                        assert not decoded[y ^ (1 << j)] & ~z
                        edges += 1
            for x, w in product(words(n), words(m)):
                y = x | ones | sum(g for j, g in enumerate(blocks) if w >> j & 1)
                assert decoded[y] == w
                oncode += 1
    print("independent ports", points, "cover edges", edges, "projected words", oncode)


if __name__ == "__main__":
    forward()
    reverse()
    projection()
