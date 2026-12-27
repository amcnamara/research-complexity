"""Small tests of support coloring, independent of proof trees."""
from functools import cache
from itertools import combinations


def value(table, z):
    return table >> z & 1


def included(x, y):
    return x & y == x


def family(n, r):
    # One coloring per r-subset, injective there. Use only r colors.
    for sub in combinations(range(n), r):
        colors = [0]*n
        for i, x in enumerate(sub):
            colors[x] = i
        yield colors


def image(word, colors):
    s = 0
    for i, c in enumerate(colors):
        if word >> i & 1:
            s |= 1 << c
    return s


def pull(word, colors, selected):
    return word & sum(1 << i for i, c in enumerate(colors) if selected >> c & 1)


def passes(table, z, colors, q, a, depth):
    # Both positive circuits on colors. The actual proof uses the cheaper one.
    def ground(w):
        return value(table, pull(z, colors, w))

    @cache
    def prune(w, j):
        if not j or not ground(w):
            return ground(w)
        return sum(prune(w & ~(1 << c), j-1) for c in range(q)) >= q-a

    w = image(z, colors)
    small = any(ground(f) for f in range(1 << q) if f.bit_count() <= a)
    return small, bool(prune(w, depth))


def uniform():
    n = 4
    words = range(1 << n)
    edges = [(x, x | 1 << i) for x in words for i in range(n) if not (x >> i & 1)]
    cases = systems = 0
    for table in range(1 << (1 << n)):
        if any(value(table, x) > value(table, y) for x, y in edges):
            continue
        systems += 1
        for r in range(2, n+1):
            for a in range(1, r):
                for z in words:
                    target = any(included(x, z) and x.bit_count() <= a and value(table, x)
                                 for x in words)
                    lhs = rhs = True
                    for colors in family(n, r):
                        x, y = passes(table, z, colors, r, a, r-a)
                        assert target <= x <= value(table, z)
                        assert target <= y <= value(table, z)
                        if image(z, colors).bit_count() == z.bit_count():
                            assert target == x == y
                        lhs &= x
                        rhs &= y
                        cases += 1
                    if z.bit_count() <= r:
                        assert target == lhs == rhs
    print("positive tables", systems, "colored checks", cases)


def rails(table, z, colors, b):
    n = len(colors)
    present = image(z, colors)
    # The ordinary circuit is a truth table DNF. On a selected color
    # an alternative present label supplies the negative rail.
    for f in range(1 << b):
        if not included(f, present):
            continue
        positive = pull(z, colors, f)
        negative = sum(1 << i for i, c in enumerate(colors) if
                       not (f >> c & 1) or (image(z & ~(1 << i), colors) >> c & 1))
        for term in range(1 << n):
            if (value(table, term) and included(term, positive)
                    and included((1 << n)-1-term, negative)):
                return True
    return False


def ordinary():
    n = 3
    cases = 0
    for b in range(1, n+1):
        for table in range(1 << (1 << n)):
            for z in range(1 << n):
                target = any(included(s, z) and value(table, s) for s in range(1 << n))
                out = True
                for colors in family(n, b):
                    hit = rails(table, z, colors, b)
                    assert target <= hit
                    out &= hit
                    cases += 1
                if z.bit_count() <= b:
                    assert target == out
    print("ordinary tables", 1 << (1 << n), "colored checks", cases)


def collision():
    colors = [0, 1, 1, 2, 3, 4, 5]
    table = sum(1 << x for x in range(128) if x & 1 or included(14, x))
    assert passes(table, 14, colors, 6, 2, 3) == (True, True)
    assert not any(included(x, 14) and x.bit_count() <= 2 and value(table, x)
                   for x in range(128))
    print("merging labels 2 and 3 yields spurious acceptance")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    uniform()
    ordinary()
    collision()
