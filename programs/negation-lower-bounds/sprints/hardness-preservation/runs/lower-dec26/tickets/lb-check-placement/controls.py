"""Independent stress tests for the placement implication. Run without -O."""

from functools import cache
from itertools import product
from math import gcd

# Letter (i, d, u) adds d times (other coordinate + u) on axis i.
MOVES = tuple(product(range(2), (-1, 1), range(2)))
UP = ((1, 1, 0), (0, 1, 0))
DOWN = ((0, -1, 0), (1, -1, 0))


def apply(z, letter):
    axis, sign, offset = letter
    out = list(z)
    out[axis] += sign * (z[1 - axis] + offset)
    return tuple(out)


def units(axis, d):
    pair = ((axis, -1, int(d < 0)), (axis, 1, int(d > 0)))
    return pair * abs(d)


@cache
def translate(axis, d):
    if not d:
        return ()
    # Realize a fixed translation word from the trace identity in transfer.md.
    weights = [1, 3, 7]
    while weights[-1] < abs(d):
        weights.append(3 * weights[-1] - weights[-2])
    rem, digits = abs(d), []
    for w in reversed(weights):
        c, rem = divmod(rem, w)
        assert c <= 2
        digits.append(c if d > 0 else -c)
    word = units(axis, digits.pop())
    for f, g in ((UP, DOWN), (DOWN, UP)):
        leg = ()
        for c in digits + [0]:
            if leg or c:
                leg = g + leg + f + units(axis, c)
        word += leg
    return word


def prefixes():
    # Distinct endpoint labels choose their offsets independently even for
    # a stay. Check joint uniqueness across *all* intermediate sources.
    pairs = visits = many = wraps = 0
    for s, k in product(range(1, 5), (2, 3)):
        offsets = tuple(product(range(k), repeat=2))
        for R in range(k * s, k * (s + 1)):
            def rep(u, offset):
                return tuple(R * x // s + a for x, a in zip(u, offset))

            for letter in (*MOVES, None):
                seen = set()
                linear = (letter[:2] + (0,),) if letter else ()
                for u in product(range(s), repeat=2):
                    raw = apply(u, letter) if letter else u
                    v = tuple(x % s for x in raw)
                    seam = tuple(R * (x // s) for x in raw)
                    for a, b in product(offsets, repeat=2):
                        start, end = rep(u, a), rep(v, b)
                        moved = apply(start, linear[0]) if linear else start
                        d = tuple(y - x + w for x, y, w in zip(moved, end, seam))
                        assert max(map(abs, d)) <= 5 * k
                        word = linear + translate(0, d[0]) + translate(1, d[1])
                        z, points = start, {start}
                        for j in range(len(word) + 1):
                            key = d, j, z
                            assert key not in seen
                            seen.add(key)
                            visits += 1
                            if j < len(word):
                                z = tuple(x % R for x in apply(z, word[j]))
                                points.add(z)
                        assert z == end
                        pairs += 1
                        many += len(points) < len(word) + 1
                        wraps += any(seam)
    print("pairs, positions, revisiting pairs, wrapping pairs", pairs, visits, many, wraps)


def large_sides():
    # Independent integer-lift discard bound. Test the tight power threshold,
    # a large remainder, and an extremely large coprime size for fixed r.
    for r in (2**32 + 1, 2**61 - 1):
        k = (100 * r - 1).bit_length()
        D = 256 * r
        W = D * 3**(2*k)
        discarded = 4 * k * (6*W + 1)**2 * (2 * 3**(2*k) + 5)**2
        for s in (r**10, r**10 + 1, r**10 + W - 1, r**95 + 1):
            assert W < s and 8 * discarded <= s**2
            assert 4 * ((s // W) * (W // D) * D)**2 >= s**2
            if s % r == 1:
                assert gcd(s, r) == 1
            m, d = 100*k, 36*k
            assert ((m - d) * s**2) // (8 * m**2 * D**2) > r
    print("integer lift and survivor estimates checked for 8 sides")


def exposed():
    # Four ports on one old shore, three links on the other. List all
    # external port sets consistent with covering the links locally.
    cases = []
    for chosen in product((0, 1), (1, 2), (2, 3)):
        if len(set(chosen)) == 3:
            cases.append(frozenset(range(4)).difference(chosen))
    assert sorted(tuple(c) for c in cases) == [(0,), (1,), (2,), (3,)]
    return cases


def cycle(*order):
    p = list(range(13))
    for a, b in zip(order, order[1:] + order[:1]):
        p[a] = b
    assert sorted(p) == list(range(13))
    return p


def supports(fault):
    # Two disjoint K_2,2 graphs, each with one padding pair. All indices
    # are at one toy point. Paths go through several private indices there.
    # Test a duplicated color, a spare old pair and one physical padding pair.
    shared = 6 if fault == "alias" else 9
    perms = [cycle(), cycle(0, 6, 7, 1, 8), cycle(3, shared, 4, 10, 11), cycle()]
    exposed_sets = exposed()
    enabled = {}
    ignored = []

    def external(u, c):
        # Every port has one external slot. Vary the ordering on the left.
        return 3 * (7*u + c) + (u + c) % 3

    for u in range(13):
        # Use a different slot from both the external edge and the one
        # internal edge at port zero, whose position is (u + 1) modulo 3.
        ignored.append(3 * (7*u) + (u+2) % 3)
        enabled[external(u, 0)] = 1 << (3*u) if u < 6 else 0
        for c in (1, 2):
            if perms[c][u] != u:
                enabled[external(u, c)] = 1 << (3*u + 1) if u < 6 else 0
    if fault == "twin":
        enabled[external(0, 3)] = 0
    # Missing external entries are pinned low. Zero mask means pinned high.
    # Both path interiors and the additional physical padding pair are high.
    slots = {bit: pos for pos, bit in enabled.items() if bit}
    assert len(slots) == 10
    for j in range(18):
        if 1 << j not in slots:
            slots[1 << j] = ignored.pop()
            assert slots[1 << j] not in enabled
    assert len(set(slots.values())) == 18
    assert all(0 <= p < 3 * (7*13 + 1) for p in slots.values())

    # Exhaust the exposed ports of the 13 left paths, then check the
    # resulting exposed sets against the local table on each right path.
    choices = [[c for (c,) in map(tuple, exposed_sets) if external(u, c) in enabled]
               for u in range(13)]
    masks = set()
    for colors in product(*choices):
        right = [set() for _ in range(13)]
        bits = 0
        for u, c in enumerate(colors):
            right[perms[c][u]].add(c)
            bits |= enabled[external(u, c)]
        if all(cs in exposed_sets for cs in right):
            masks.add(bits)
    return masks


def split_test():
    # All three flags per row vary. Padding has its own independent bit.
    def one(x):
        return bool(x & 64 and ((x & 9) == 9 or (x & 18) == 18))

    all_masks = [supports(f) for f in ("none", "twin", "alias")]
    errors = [[0, 0] for _ in all_masks]
    hits = 0
    for x in range(1 << 18):
        expected = one(x) and one(x >> 9)
        hits += expected
        for err, masks in zip(errors, all_masks):
            actual = any(x & y == y for y in masks)
            if actual != expected:
                err[int(expected)] += 1
    print("18-bit positives, [false positives, false negatives] clean, twin, alias", hits, errors)
    assert hits == 112**2 and errors[0] == [0, 0]
    assert errors[1][0] > 0 and errors[1][1] == 0
    assert errors[2][0] == 0 and errors[2][1] > 0


if __name__ == "__main__":
    large_sides()
    prefixes()
    split_test()
