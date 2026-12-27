"""Exhaustive finite checks of the extraction, including arbitrary gates on holes."""

from functools import lru_cache
from itertools import product


def bits(x):
    while x:
        bit = x & -x
        yield bit
        x -= bit


def subwords(x):
    z = x
    while True:
        yield z
        if not z:
            break
        z = (z-1) & x


def colorings(positions, d, classes=()):
    # One representative per partition into at most d nonempty classes.
    if not positions:
        yield classes
        return
    i = positions & -positions
    for j in range(len(classes)):
        merged = classes[:j] + (classes[j] | i,) + classes[j+1:]
        yield from colorings(positions ^ i, d, merged)
    if len(classes) < d:
        yield from colorings(positions ^ i, d, classes + (i,))


@lru_cache(None)
def offers(active, outside, d, t):
    result = []
    for groups in colorings(outside, d):
        row = []
        for chosen in range(1 << len(groups)):
            if chosen.bit_count() > t:
                continue
            selected = [g for i, g in enumerate(groups) if chosen >> i & 1]
            if not all(active & g for g in selected):
                continue
            present = active & sum(selected)
            negative = outside ^ sum(selected)
            for g in selected:
                for b in bits(g):
                    if active & (g ^ b):
                        negative |= b
            assert (negative | present) == outside
            row.append((present, negative))
        result.append(row)
    return result


def rail_dnf(accepted, outside, p, q):
    # Direct positive evaluation of the ordinary truth-table DNF on two rails.
    return any(not (w & ~p or (outside ^ w) & ~q) for w in accepted)


def palette_checks():
    positives = sparse = dense = collisions = 0
    outside = 31
    for d in range(2, 5):
        for j in range(1, d):
            t = d-j
            for z in subwords(outside):
                rows = offers(z, outside, d, t)
                if z.bit_count() <= t:
                    # A true word. Require the exact retained set and take
                    # a separator rejecting every other Boolean input.
                    assert all(any(p == z and rail_dnf([z], outside, p, q)
                                   for p, q in row) for row in rows)
                    positives += 1
                    collisions += sum(bool(p & q) for row in rows for p, q in row if p == z)
                # A false word. Maximize both chances of erroneous acceptance.
                # The U test passes whenever fewer than j outside bits were erased.
                dense_case = z.bit_count() >= d
                allowed = [w for w in subwords(outside)
                           if dense_case or w.bit_count() > t or w & ~z]
                assert not all(any((z ^ p).bit_count() < j and
                                   rail_dnf(allowed, outside, p, q) for p, q in row)
                               for row in rows)
                # In the sparse case one row has no collision at any palette.
                if not dense_case:
                    assert any(all(not (p & q) and p.bit_count() <= t
                                   for p, q in row) for row in rows)
                    sparse += 1
                else:
                    assert any(all((z ^ p).bit_count() >= j for p, q in row) for row in rows)
                    dense += 1
    print("outside tests: true", positives, "sparse false", sparse, "dense false", dense,
          "true offers with collisions", collisions)


def code(x, y, mode):
    # f(x) = low bit of x. Ten labels. Both independent and mixed versions.
    u, v = x & 1, y & 1
    a, b = x >> 1, y >> 1
    extra = ((a & b) << 8) | (((u & b) | (v & a)) << 9) if mode else 0
    groups = 7 * a + 56 * b if mode < 2 else 7 * (a | b)
    return groups | (u << 6) | (v << 7) | extra


def examples():
    m, a, d = 10, 2, 3
    b, universe = m-1-d-a, (1 << m)-1
    markers = 3 << 6
    left = lambda z: z.bit_count() > a or bool(z & markers)
    right = lambda z: z.bit_count() > b or z & markers == markers
    us = [z for z in range(1 << m) if z.bit_count() <= a and left(z)]
    vs = [z for z in range(1 << m) if z.bit_count() <= b and right(z)]
    assert all(i & k for i in us for k in vs)
    strict = checked = fill_errors = drop_errors = 0
    for mode in range(3):
        for x, y in product(range(4), repeat=2):
            xy = code(x, y, mode)
            for w, v in product(range(4), repeat=2):
                if not (x & ~w or y & ~v):
                    assert not xy & ~code(w, v, mode)
            f = bool((x | y) & 1)
            assert any(not i & ~xy for i in us) == f
            assert any(not k & xy for k in vs) != f
            strict += xy != (code(x, 0, mode) | code(0, y, mode))
        for swap in range(2):
            p = lambda x, y: code(y, x, mode) if swap else code(x, y, mode)
            r = p(0, 2)
            j = r.bit_count()-a
            t = d-j
            assert j == 1 and t == 2
            outside = universe ^ r
            for x in range(4):
                s = p(x, 0)
                z = s & outside
                goal = bool(x & 1)
                # D is OR of all outside coordinates. It satisfies the
                # weak tests, with no guarantees on subsets of dense zeros.
                if goal and z.bit_count() <= t:
                    assert z
                if not goal and z.bit_count() < d:
                    assert not z
                high = not right(universe ^ (r | z))
                rows = offers(z, outside, d, t)

                def compute(fill=False, omit_d=False):
                    inside = r if fill else r & s
                    return high or all(any(left(inside | yes) and (omit_d or bool(yes))
                                           for yes, _ in row) for row in rows)

                assert compute() == goal
                fill_errors += compute(fill=True) != goal
                drop_errors += compute(omit_d=True) != goal
                checked += 1
    assert strict and fill_errors and drop_errors
    print("opposite supports", len(us)*len(vs), "strict mixed inclusions", strict,
          "axis checks", checked, "errors with inside filled", fill_errors,
          "errors without separator", drop_errors)


if __name__ == "__main__":
    palette_checks()
    examples()
