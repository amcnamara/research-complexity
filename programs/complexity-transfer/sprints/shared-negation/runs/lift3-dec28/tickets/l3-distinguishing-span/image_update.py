"""Small algebraic checks of image updates with affine marginals and key changes."""

from functools import cache
from itertools import product


def dot(x, y):
    return (x & y).bit_count() % 2


def key(bits, x):
    return sum(dot(c, x) << i for i, c in enumerate(bits))


def row(x):
    return frozenset((j, (x >> j) & 1) for j in range(3))


def table(keybits, pts):
    d = {}
    for x in pts:
        a = key(keybits, x)
        d[a] = d.get(a, frozenset()) | row(x)
    return d


def scrub(d):
    # All rows in this toy are present when indexed, but may have missing flags.
    return {a: r for a, r in d.items() if len({j for j, _ in r}) == 3}


def below(d, full):
    return all(a in full and r <= full[a] for a, r in d.items())


@cache
def affsum(x, y):
    # Check the simultaneous projection rule, including partially missing rows.
    linear = [(u, {dot(v, u) for v in x}, {dot(v, u) for v in y}) for u in range(8)]
    return frozenset(i for i in range(8)
                     if all(any(dot(u, i) == (b ^ c) for b in L for c in R)
                            for u, L, R in linear))


def projections(x, y):
    def proj(d, j):
        return frozenset(a + 4*b for a, r in d.items() for i, b in r if i == j)

    x, y = scrub(x), scrub(y)
    allowed = affsum(frozenset(x), frozenset(y))
    out = {a: set() for a in allowed}
    for j in range(3):
        for v in affsum(proj(x, j), proj(y, j)):
            if v % 4 in out:
                out[v % 4].add((j, v//4))
    return scrub(out)


def path(new, old, temp, d, expected):
    # Append the temporary key. Replace one bit at each stage, then drop.
    bits = old + (temp,)
    vectors = list(d)
    for h in range(3):
        bits = new[:h] + old[h:] + (temp,)
        if len({key(bits, x) for x in expected}) < len(expected):
            return None
        dt = table(bits, vectors)
        for r in dt.values():
            assert len(r) == 3
        vectors = [sum(b << j for j, b in r) for r in dt.values()]
    return table(new, vectors)


def check():
    # Y has two bits, the third bit is auxiliary. C keeps the first bit and may drop the second.
    spaces = {(0,), (0, 1), (0, 2), (0, 3), (0, 1, 2, 3)}
    old_keys = ((1, 2), (2, 4), (3, 5), (5, 6))
    new_keys = ((0, 0), (3, 1), (4, 6))
    sums = paths = partial = collisions = 0
    for W, e0, e1, a, H, C in product(spaces, range(4), range(4), range(4), old_keys, (1, 3)):
        def fiber(x):
            return {y+4*z for y in W for z in range(2) if ((y ^ z*e0 ^ x) & 1) == 0}

        if len({key(H, x) for x in fiber(0)}) != len(fiber(0)):
            continue
        W1 = set(W) | {x ^ a for x in W}
        for R, lam, c in product((0, 1, 2), range(2), range(2)):
            Q = lam*a ^ c*e1
            left = table(H, fiber(R))
            right = table(H, fiber(Q))
            true = fiber(R ^ Q)
            expected = {y+4*z for y in W1 for z in range(2) if (y & C) ^ z*e1 == R}
            on = bool(fiber(1))
            for trim in (False, True):
                if trim and left:
                    left = dict(left)
                    l = min(left)
                    left[l] = left[l] - {(0, 1), (0, 0)}
                    partial += 1
                total = projections(left, right)
                assert below(total, table(H, true))
                if on and not trim:
                    assert total == table(H, true)
                sums += 1
                # Surviving complete old rows determine actual new pairs.
                lifted = set()
                for r in total.values():
                    assert len(r) == 3
                    x = sum(b << j for j, b in r)
                    if x & 4:
                        continue
                    z = x ^ lam*a
                    if (((z & C) ^ c*e1 ^ R) & 2) == 0:
                        lifted.add(z+4*c)
                assert lifted <= expected
                if on and not trim:
                    assert lifted == {x for x in expected if x >> 2 == c
                                      and ((x & 3) ^ lam*a) in W}
                for new in new_keys:
                    for temp in (1, 2, 4, 7):
                        routed = path(new, H, temp, lifted, expected)
                        if routed is not None:
                            assert routed == table(new, lifted)
                            paths += 1
                            collisions += (len(routed) < len(lifted))
    return sums, partial, paths, collisions


if __name__ == "__main__":
    print("sums, trimmed, routes, collisions", check())
