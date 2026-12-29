"""Finite checks of the signed estimates on synthetic binary cubes only."""
from fractions import Fraction as F
from itertools import product
from math import prod


def dot(x, y):
    return (x & y).bit_count() % 2


def swap(z, n):
    return (z >> n) | ((z % (1 << n)) << n)


def sign(z, n):
    return (-1) ** dot(z % (1 << n), z >> n)


def subspaces(bits):
    # Extend closed sets by one generator and deduplicate sets of points.
    rows = {frozenset([0])}
    for x in range(1, 1 << bits):
        rows |= {v.union(y ^ x for y in v) for v in rows if x not in v}
    return rows


def dim(v):
    d = len(v).bit_length() - 1
    assert len(v) == 1 << d
    return d


def slices(n):
    bits = 2 * n
    masks = range(1 << bits)
    count = translated = 0
    for v in subspaces(bits):
        dual = [x for x in masks if not any(dot(x, y) for y in v)]
        radical = {x for x in v if swap(x, n) in dual}
        k = dim(dual)
        total = 0
        for j in masks:
            u = {x for x in v if not (x & ~j)}
            h = dim(u) - dim(u & radical)
            assert h == j.bit_count() - k + dim(
                [x for x in dual if not x & j]
            ) - dim(u & radical)
            # Live probability 1/3 at each bit, denominator 3**bits.
            total += h * 2 ** (bits - j.bit_count())
            count += 1
            if n == 2:
                for omega in masks:
                    sq = sum(sum(sign(a ^ z, n) * (-1) ** dot(z, omega)
                                 for z in u) ** 2 for a in v)
                    assert sq * (1 << h) <= len(v) * len(u) ** 2
                    translated += 1
        assert total >= (bits - 3 * k) * 3 ** (bits - 1)
    print(f"{bits} bits: {count} rank checks, {translated} translate checks")


def stage():
    # One stage. The four indicated coordinates may be dependent.
    # A pattern (i,b) requires all coordinates of i to match b.
    patterns = [(1, 0), (2, 2), (6, 2), (7, 1), (10, 10), (13, 9), (15, 7)]
    masks = range(16)
    c0, c1 = F(5, 4), F(2)
    assert F(1, 4) + c1 / 2 == c0
    checked = sharp = mixed = 0
    for v in subspaces(4):
        for offset in masks:
            if any((x ^ offset) < offset for x in v):
                continue
            space = [x ^ offset for x in v]
            lists = []
            for i, b in patterns:
                matches = [x for x in space if x & i == b]
                if not 0 < len(matches) < len(space):
                    continue
                t = dim(space) - dim(matches)
                # Extract a minimal literal basis directly by equality of events.
                a = next(j for j in masks if j & ~i == 0 and j.bit_count() == t
                         and [x for x in space if (x ^ b) & j == 0] == matches)
                values = []
                for x, j in product(space, masks):
                    sub = [z for z in space if not (x ^ z) & ~j]
                    active = [z for z in sub if z & i == b]
                    y = 0 if (x ^ b) & a & ~j else c1 ** (a & j).bit_count()
                    actual = c1 ** (dim(sub) - dim(active)) if active else 0
                    assert actual <= y <= c1 ** t
                    sharp += int(actual < y)
                    checked += 1
                    values.append(y)
                assert sum(values) == len(values) * c0 ** t
                lists.append((a, t, values))
            for tup in product(lists, repeat=3):
                used = 0
                rank = 0
                cap = F(1)
                for a, t, _ in tup:
                    b = a | used
                    if dim({x & b for x in space}) == rank + t:
                        used, rank = b, rank + t
                        cap *= c0 ** t
                    else:
                        cap *= c1 ** t
                mass = sum(prod(row) for row in zip(*(z[2] for z in tup)))
                assert mass <= cap * len(space) * 16
                mixed += 1
    assert sharp > 0
    print(f"{checked} weight checks, {sharp} strict, {mixed} ordered triples")

def paths():
    n = 4
    cube = list(range(1 << (2 * n)))
    tested = 0
    for variant in range(32):
        # Each affine history has its own ordinary predicate. Some second
        # affine questions are dependent. Ordinary conditions may further
        # force values even on an affine split of equal positive mass.
        first = (variant * 17 + 5) % 256

        def second(a, b):
            return first if a == b else ((variant + 53) * (a + b + 3) ^ a) % 256

        def zero(x, label):
            i = (variant + 3 * label) % 8
            j = (i + 1 + label % 7) % 8
            k = (i + 5) % 8
            return int(not (((x >> i) & (x >> j) & 1) or
                            ((~x >> j) & (x >> k) & 1)))

        def out(a, b, c, d):
            return (-1) ** ((a & d) ^ (b | c) ^ (variant & d))

        def actual(x):
            a = dot(first, x)
            b = 1 - zero(x, 1 + a)
            c = dot(second(a, b), x)
            d = 1 - zero(x, 4 + 4*a + 2*b + c)
            return sign(x, n) * out(a, b, c, d)

        # Expand each ordinary branch by 1_Z or 1 - 1_Z on its own
        # affine history. Compare with raw execution on every point.
        total = mass = scale = 0
        for a, c in product((0, 1), repeat=2):
            for (b, p, u), (d, q, v) in product(
                    ((0, 1, 1), (1, 0, 1), (1, 1, -1)), repeat=2):
                space = [x for x in cube if dot(first, x) == a
                         and dot(second(a, b), x) == c]
                if not space:
                    continue
                term = sum(sign(x, n) * zero(x, 1+a) ** p *
                           zero(x, 4 + 4*a + 2*b + c) ** q for x in space)
                scale = max(scale, F(abs(term), len(space)))
                total += out(a, b, c, d) * u * v * term
                mass += len(space)
        assert mass == len(cube) * 3**2
        assert sum(map(actual, cube)) == total
        assert abs(total) <= mass * scale
        tested += 1
    print(f"{tested} adaptive trees on {len(cube)} points each")


if __name__ == "__main__":
    paths()
    stage()
    slices(2)
    slices(3)
