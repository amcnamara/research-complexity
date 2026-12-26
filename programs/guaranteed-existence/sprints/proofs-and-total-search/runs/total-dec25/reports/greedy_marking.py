"""Finite checks for the greedy marking argument, Python 3.10 or newer."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in compositions(total - x, length - 1):
            yield (x,) + rest


def table(bounds):
    def merge(a, j, direction):
        u = a[:j] + a[j + 1:]
        if j + direction < 0:
            return d(u)
        if j + direction == len(a):
            return F(0)
        r = j - (direction < 0)
        return d(u[:r] + (u[r] + a[j],) + u[r + 1:])

    def choices(a):
        result = {}
        for j, x in enumerate(a):
            # The best retained t positions other than j are the largest t.
            outside = sum(a)
            for t, y in enumerate(sorted(a[:j] + a[j + 1:], reverse=True) + [0]):
                if t == len(bounds):
                    break
                if outside <= bounds[t]:
                    result[j] = (merge(a, j, -1) - merge(a, j, 1)) / x
                    break
                outside -= y
        return result

    @cache
    def d(a):
        if not a:
            return F(1)
        values = set(choices(a).values())
        assert len(values) <= 1, a
        return values.pop() if values else F(0)

    return d, choices


def ordered_weights(m, i, d):
    # Undo the prefix-sum change of variables to obtain the gap weights.
    weights = defaultdict(F)
    for alpha in compositions(m - i, i + 1):
        a = tuple(x + 1 for x in alpha[1:])
        count = factorial(m) // prod(map(factorial, alpha))
        poly = {(0,) * (i + 1): count * d(a)}
        for r, power in enumerate(alpha):
            for _ in range(power):
                new = defaultdict(F)
                for exponents, value in poly.items():
                    for slot in range(max(r - 1, 0), r + 1):
                        e = list(exponents)
                        e[slot] += 1
                        new[tuple(e)] += value if slot == r else -value
                poly = new
        for key, value in poly.items():
            weights[key] += value
    return weights


def check_block():
    m = 5
    d, _ = table((4, 2))
    labels = range(m)
    pairs = list(combinations(labels, 2))
    size = 1 << len(pairs)
    weights = [ordered_weights(m, i, d) for i in range(m + 1)]
    orders = []
    for perm in permutations(labels):
        mask = sum(1 << r for r, (u, v) in enumerate(pairs) if perm.index(u) > perm.index(v))
        orders.append((perm, mask))

    @cache
    def atoms(marked):
        out = []
        for perm, mask in orders:
            gaps = [0]
            for v in perm:
                if v in marked:
                    gaps.append(0)
                else:
                    gaps[-1] += 1
            out.append((mask, weights[len(marked)][tuple(gaps)] / factorial(m)))
        return out

    def character(mask, order):
        h = set()
        for r in order:
            u, v = pairs[r]
            if mask >> r & 1 and u not in h and v not in h:
                h.update((u, v))
        return sum((-w if (mask & x).bit_count() % 2 else w)
                   for x, w in atoms(frozenset(h)))

    def literal(u, v):
        return 1 << pairs.index(tuple(sorted((u, v)))), int(u > v)

    def cube(arcs):
        mask = bits = 0
        for u, v in arcs:
            flag, sign = literal(u, v)
            mask |= flag
            bits |= flag * sign
        return mask, bits

    stars = [cube((u, v) for v in labels if v != u) for u in labels]
    triangles = [cube(((u, v), (v, w), (w, u)))
                 for u, v, w in permutations(labels, 3) if min(u, v, w) == u]
    for order in (range(len(pairs)), range(len(pairs) - 1, -1, -1)):
        values = [character(s, order) / size for s in range(size)]
        for r in range(len(pairs)):
            bit = 1 << r
            for s in range(size):
                if not s & bit:
                    x, y = values[s], values[s | bit]
                    values[s], values[s | bit] = x + y, x - y
        assert sum(values) == 1
        for mask, bits in stars:
            assert sum(v for s, v in enumerate(values) if s & mask == bits) == 0
        deleted = [0 if any(s & f == b for f, b in stars) else v
                   for s, v in enumerate(values)]
        assert sum(deleted) == 1

        @cache
        def mass(f, b):
            if f == size - 1:
                return deleted[b]
            bit = (f + 1) & ~f
            return mass(f | bit, b) + mass(f | bit, b | bit)

        peak = 0
        count = 0
        for f in range(size):
            b = f
            while True:
                v = mass(f, b)
                if any(f & a == a and b & a == t for a, t in stars):
                    assert v == 0
                if any(f & a == a and b & a == t for a, t in triangles):
                    peak = max(peak, abs(v))
                count += 1
                if not b:
                    break
                b = (b - 1) & f
        print("first pair", pairs[order[0]], "cubes", count, "triangle peak", peak)
        assert peak > 0 and count == 3 ** len(pairs)


if __name__ == "__main__":
    count = 0
    for bounds in ((4, 2), (8, 4, 2), (16, 8, 4, 2)):
        d, choices = table(bounds)
        for length in range(1, 7):
            for a in product(range(1, 6), repeat=length):
                d(a)
                c = choices(a)
                if c:
                    assert all(x != 1 or j in c for j, x in enumerate(a))
                count += 1
    print(count, "ordered tuples")
    _, bad = table((5, 3))
    assert bad((3, 3)) == {0: F(1, 9), 1: 0}
    print("broken thresholds", bad((3, 3)))
    check_block()
