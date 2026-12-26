"""All positive cofactors and guards on up to three bits, without a size cap."""
from functools import cache
from itertools import product


def bit(table, w):
    return (table >> w) & 1


@cache
def increasing(m):
    words = range(1 << m)
    edges = [(u, u | (1 << i)) for i in range(m) for u in words if not u >> i & 1]
    return tuple(t for t in range(1 << len(words))
                 if all(bit(t, u) <= bit(t, v) for u, v in edges))


def sources(m):
    inc = increasing(m)
    for a, b, g in product(inc, repeat=3):
        if a & ~b:
            continue
        f = a | (b & ~g)
        if f in inc:
            yield a, b, g, f


def check(m):
    words = range(1 << m)
    pairs = list(product(words, repeat=2))
    grid = list(product(words, repeat=4))
    inc = increasing(m)

    # A truth table on four m-bit blocks is stored in a single integer.
    @cache
    def cross(table, op):
        ans = 0
        for i, (x, u, y, v) in enumerate(grid):
            if any(bit(table, op(w, z)) for w in (x, u) for z in (y, v)):
                ans |= 1 << i
        return ans

    @cache
    def left(g):
        return sum(1 << i for i, (x, u, _, _) in enumerate(grid)
                   if bit(g, x) or bit(g, u))

    @cache
    def right(g):
        return sum(1 << i for i, (_, _, y, v) in enumerate(grid)
                   if bit(g, y) or bit(g, v))

    @cache
    def direct(h):
        return sum(1 << i for i, (x, u, y, v) in enumerate(grid)
                   if h[(x << m) | y] or h[(x << m) | v] or h[(u << m) | y] or h[(u << m) | v])

    count = no_join = no_cross = 0
    for a, b, g, f in sources(m):
        count += 1
        h = {(x, y): bit(a, x | y) | bit(f, x & y) for x, y in pairs}
        for x, y in pairs:
            assert h[x, x] == bit(f, x)
            assert h[x, y] == h[y, x]
            assert h[x, y] == (bit(a, x | y) or (bit(b, x & y) and not bit(g, x)))
            for i in range(m):
                assert h[x, y] <= h[x | (1 << i), y]
        actual = direct(tuple(h.values()))
        low, upper = cross(a, int.__or__), cross(b, int.__and__)
        high = cross(g, int.__and__)
        for guard in (high, left(g), right(g), left(g) | right(g)):
            assert actual == low | (upper & ~guard)
        no_join += cross(f, int.__and__) != (cross(a, int.__and__) | (upper & ~high))
        no_cross += any((h[x, x] or h[y, y]) !=
                        (bit(a, x) or bit(a, y) or
                         ((bit(b, x) or bit(b, y)) and not (bit(g, x) or bit(g, y))))
                        for x, y in pairs)
    print(m, count, count * len(grid), no_join, no_cross)


if __name__ == "__main__":
    print("bits, sources, grid words, failures without join, failures without crosses")
    for width in range(1, 4):
        check(width)
