"""Exact, small controls for signed tests and isolation on product fibers."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & mask


def threshold(x, weights, cutoff, strict):
    value = sum(w for i, w in enumerate(weights) if x >> i & 1)
    return value > cutoff if strict else value >= cutoff


def restriction(weights, cutoff, strict=False):
    """Compare all restrictions with the biased product formula, p = 1/9."""
    t = len(weights)
    cube = range(1 << t)
    f = [threshold(x, weights, cutoff, strict) for x in cube]
    neg = sum(1 << i for i, w in enumerate(weights) if w < 0)
    changes = 0
    for free in cube:
        fixed = (1 << t) - 1 - free
        for x in subsets(fixed):
            low = x | (free & neg)
            high = x | (free & ~neg)
            varies = len({f[x | y] for y in subsets(free)}) == 2
            assert f[high] - f[low] == varies
            # Each star has weight one and each fixed outcome has weight four.
            changes += varies * 4**fixed.bit_count()
    drift = 0
    for x in cube:
        k = (x ^ neg).bit_count()
        drift += f[x] * (5**k * 4**(t-k) - 4**k * 5**(t-k))
    assert changes == drift
    failure = Fraction(changes, 9**t)
    assert failure**2 <= 4 * (Fraction(82, 81)**t - 1)
    return failure


def restrict_examples():
    # The two middle-layer tests differ only on ties. The heavy pair can
    # cancel exactly, exposing the least significant bit.
    huge = 1 << 400
    for name, weights, cutoff in [
        ("middle", [1] * 8, 4),
        ("signed", [1, -1] * 4, 0),
        ("heavy", [huge, -huge, 16, -16, 2, -2, 1, -1], 0),
        ("separated", [(-2)**(50*i) for i in range(8)], 1),
    ]:
        print(name, "weak, strict", restriction(weights, cutoff),
              restriction(weights, cutoff, True))
    # A test can survive every single flip at zero but fail on their union.
    assert all(x.bit_count() < 2 for x in (0, 1, 2, 4))
    assert (1 | 2).bit_count() >= 2


def reduce_vector(v, basis):
    while v and (i := v.bit_length() - 1) in basis:
        v ^= basis[i]
    return v


@cache
def degree(base, fiber):
    """Least binary degree from the squarefree evaluation rows on the fiber."""
    assert base in fiber
    # A constant coordinate cannot improve the minimum degree.
    varying = 0
    for x in fiber:
        varying |= base ^ x
    target = 1 << fiber.index(base)
    basis = {}
    for mon in sorted(subsets(varying), key=int.bit_count):
        row = sum(((x & mon) == mon) << i for i, x in enumerate(fiber))
        row = reduce_vector(row, basis)
        if row:
            basis[row.bit_length() - 1] = row
        if not reduce_vector(target, basis):
            return mon.bit_count()
    raise AssertionError("full degree did not span the point")


def project(x, indices):
    return sum(((x >> pos) & 1) << j for j, pos in enumerate(indices))


LEFT = ((0, 1, 2, 3), (4, 5, 6, 7))
RIGHT = ((0, 1, 4, 5), (2, 3, 6, 7))
LABELS = (0, 1, 2, 3, 2, 3, 0, 1)


def left(x, i):
    z = project(x, LEFT[i])
    if i == 0:
        return (z.bit_count() >= 2, z.bit_count() > 2)
    return (threshold(z, (2**200, -2**200, 1, -1), 0, True),)


def color(x, i):
    z = project(x, RIGHT[i])
    # Two asymmetric colorings. Zero can be isolated by a rare color.
    return (0 if z == 0 else 1 + z % 3) if i == 0 else (z.bit_count() % 2, (z & 5) == 5)


def groups(x):
    def residue(i, d):
        y = project(x, LEFT[i])
        return sum(w * (y >> j & 1) for j, w in enumerate((1, -1, 2, 1))) % d
    return residue(0, 3), residue(1, 6)


def ranks():
    bases = [project(z, LABELS) for z in range(16)]
    for part in LEFT + RIGHT:
        assert {project(x, part) for x in bases} == set(range(16))
    # Conditioning on success on the left can bias a right word.
    good = [x for x in bases if left(x, 0) == left(x ^ 1, 0)]
    assert 0 < len({project(x, RIGHT[0]) for x in good}) < 16

    def both(fn, x):
        return fn(x, 0), fn(x, 1)

    profiles = Counter()
    checked = 0
    for x in bases:
        # All 256 raw words are eligible, even with unequal copies of a label.
        r = [y for y in range(256) if both(color, y) == both(color, x)]
        rg = [y for y in r if groups(y) == groups(x)]

        def full(words):
            return degree(x, tuple(y for y in words if both(left, y) == both(left, x)))

        d, dg = full(r), full(rg)
        assert dg <= d
        profiles[d, dg] += 1
        for free in range(256):
            def restricted(words):
                return degree(x, tuple(y for y in words if not ((x ^ y) & ~free)))

            sum_degrees = 0
            for i, part in enumerate(RIGHT):
                mask = free & sum(1 << j for j in part)
                fiber = tuple(sorted(x ^ change for change in subsets(mask)
                                     if color(x ^ change, i) == color(x, i)))
                sum_degrees += degree(x, fiber)
            assert sum_degrees == restricted(r)
            lost = 0
            for i, part in enumerate(LEFT):
                mask = free & sum(1 << j for j in part)
                if any(left(x ^ change, i) != left(x, i) for change in subsets(mask)):
                    lost += mask.bit_count()
            assert d + lost >= sum_degrees
            assert dg + lost >= restricted(rg)
            checked += 1
    print("uniform local words", len(bases), "after conditioning", len(good))
    print("no sums, sums degree counts", sorted(profiles.items()))
    print("base and mask pairs checked", checked)


if __name__ == "__main__":
    assert degree(0, tuple(range(16))) == 4 and degree(5, (5,)) == 0
    restrict_examples()
    ranks()
