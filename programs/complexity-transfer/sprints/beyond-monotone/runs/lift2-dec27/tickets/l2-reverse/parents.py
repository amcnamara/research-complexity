"""The charged four-cycle and all order-separated promises on three bits."""

from collections import Counter
from functools import cache
from itertools import product

N = 4
ALL = (1 << (4*N)) - 1
STAR = 15
OUTSIDE = ALL ^ STAR


def bit(x, i):
    return x >> i & 1


def alice(a):
    return sum(1 << (4*i + bit(a, (i-1) % N) + 2*bit(a, i)) for i in range(N))


def bob(b):
    return sum(1 << (4*i+t) for i in range(N) for t in range(4)
               if (bit(b, 2*((i-1) % N) + (t & 1)) ^ bit(b, 2*i + (t >> 1))) == (i == 0))


def collision(x):
    return any((x >> (4*i) & 15).bit_count() >= 2 for i in range(N))


rows = {alice(a) for a in range(1 << N)}
columns = {bob(b) for b in range(1 << (2*N))}
x0, x1 = alice(0), alice(15)


def factors(x, f):
    h = collision(x)
    l = bool(x & STAR)
    g = (x & OUTSIDE) == OUTSIDE
    p = (x & x0) == x0 or (x & x1) == x1
    q = bool(x & ~x0)
    return dict(z=not h, s=h and l, r=h or p, m=(f and q) or (h and g), l=l, p=p)


def output(a, left, right):
    return ((left or a["s"]) and a["m"]) or (right and a["r"])


@cache
def traversal(a, b):
    """All possible paths through the cut circuit, stopping on a monotone side gate."""
    def values(t):
        d = dict(t)
        d["left"] = d["z"] or d["s"]
        d["right"] = d["z"] and d["r"]
        d["term"] = d["left"] and d["m"]
        d["root"] = d["term"] or d["right"]
        return d

    x, y = values(a), values(b)
    wires = {"root": ("term", "right"), "term": ("left", "m"),
             "left": ("z", "s"), "right": ("z", "r")}

    def follow(gate):
        assert x[gate] and not y[gate]
        if gate not in wires:
            return {"side"}
        exits = set()
        for child in wires[gate]:
            if x[child] and not y[child]:
                exits.update({gate} if child == "z" else follow(child))
        assert exits
        return exits
    return frozenset(follow("root"))


def check():
    assert OUTSIDE in columns and all(map(collision, columns))
    positive, negative = set(), set()
    for x in range(ALL+1):
        if any(row & x == row for row in rows):
            positive.add(x)
        if any(col & x == x for col in columns):
            negative.add(x)
    assert not positive & negative
    X, Y = {x for x in positive if not collision(x)}, {y for y in negative if collision(y)}
    assert X == rows
    values = {}
    for x in positive | negative:
        f = x in positive
        a = factors(x, f)
        values[x] = tuple(a.items())
        assert output(a, a["z"], a["z"]) == f
        assert output(a, a["l"], a["p"]) == f
        if x in X or x in Y:
            for z in (False, True):
                assert output(a, z, z) == z
    paths = Counter()
    forced_x, forced_y = set(), set()
    for x in X:
        for y in Y:
            stops = traversal(values[x], values[y])
            left = "left" in stops
            right = "right" in stops
            assert left == (x != x0 and not y & STAR)
            assert right == (x in (x0, x1))
            if y == OUTSIDE or x == x0:
                assert "side" not in stops
            if "side" not in stops:
                forced_x.add(x)
                forced_y.add(y)
            if left:
                assert (x & STAR).bit_count() == 1 and not x & y & STAR
            if right:
                assert x & ~y  # a fixed-row Bob split can use a present port missing on y
            paths[tuple(sorted(stops))] += 1
    assert forced_x == X and forced_y == Y
    assert paths[("left", "right")] > 0 and paths[("side",)] > 0
    print("legal", len(positive), len(negative), "hull", len(X), len(Y), len(X)*len(Y))
    print("possible exits and pair counts", sorted(paths.items()))


def arbitrary_promises():
    # Arbitrary disjoint ordered sides on a three-bit cube, including
    # nonclosed sides. An eight-bit mask gives the truth set of h.
    universe = range(8)
    families = [tuple(i for i in universe if bit(mask, i)) for mask in range(256)]
    increasing = [h for h in range(256) if all(
        bit(h, i) <= bit(h, j) for i in universe for j in universe if i & j == i)]
    assert len(increasing) == 20
    counts = Counter()
    for pos in families[1:]:
        for neg in families[1:]:
            if any(x & y == x for x in pos for y in neg):
                continue
            for h in increasing:
                X = [x for x in pos if not bit(h, x)]
                Y = [y for y in neg if bit(h, y)]
                if not X or not Y:
                    continue
                counts["triples"] += 1
                a, b = min(X), max(Y)
                assert a != 7 and b != 0  # monotonicity and nonempty opposite side
                assert all(x == a or x & ~a for x in pos)
                assert all(y == b or b & ~y for y in neg)
                for c in X:
                    counts["contexts"] += 1
                    values = {}
                    for x in pos + neg:
                        f = x in pos
                        l, g = bool(x & ~b), x & b == b
                        p, q = x & a == a or x & c == c, bool(x & ~a)
                        high = bool(bit(h, x))
                        t = dict(z=not high, s=high and l, r=high or p,
                                 m=(f and q) or (high and g), l=l, p=p)
                        assert output(t, t["z"], t["z"]) == f
                        assert output(t, l, p) == f
                        for z in (False, True):
                            assert output(t, z, z) == (z if x in X or x in Y else f)
                        values[x] = tuple(t.items())
                    for x, y in product(X, Y):
                        counts["pairs"] += 1
                        exits = traversal(values[x], values[y])
                        assert bool("side" in exits) == (x != a and y != b)
                        assert bool("left" in exits) == (x != a and not y & ~b)
                        assert bool("right" in exits) == (x & a == a or x & c == c)
                        if "left" in exits:
                            assert x & ~b and not y & ~b
                        if "right" in exits:
                            i = a if x & a == a else c
                            assert i & ~y and i & x == i
    print("three-bit ordered promises", dict(counts))


if __name__ == "__main__":
    arbitrary_promises()
    check()
