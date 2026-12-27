"""Finite tests of the two-branch argument (see pair.md). Standard library only."""
from functools import reduce
from itertools import product
from operator import xor
from random import Random


def bit(u, x):
    return (u & x).bit_count() & 1


def span(rows):
    out = {0}
    for u in rows:
        out |= {u ^ v for v in out}
    return frozenset(out)


def spaces(n):
    """Canonical independent rows for each possible row space."""
    bases = {span(()): ()}
    for u in range(1, 1 << n):
        for w, rows in list(bases.items()):
            if u not in w:
                bases.setdefault(span((*rows, u)), (*rows, u))
    return bases


def degree(table):
    a = list(table)
    assert len(a).bit_count() == 1
    for i in range(len(a).bit_length() - 1):
        for j in range(len(a)):
            if j >> i & 1:
                a[j] ^= a[j ^ (1 << i)]
    return max((j.bit_count() for j, v in enumerate(a) if v), default=0)


def odd_images(n, bases):
    """Nonsurjective affine charts: include a duplicate output and a constant.
    Varying the accepted subset already permits all translations of the image.
    """
    for w, rows in bases.items():
        k = len(rows)
        offset = (1 << (k + 2)) - 1
        names = (*rows, reduce(xor, rows, 0))
        values = [offset ^ sum(bit(u, x) << j for j, u in enumerate(names))
                  for x in range(1 << n)]
        image = sorted(set(values))
        assert len(image) == len(w)
        for mask in range(1 << len(image)):
            if mask.bit_count() % 2 == 0:
                continue
            ones = {v for j, v in enumerate(image) if mask >> j & 1}
            center = reduce(xor, ones, 0)
            lift = values.index(center)
            table = tuple(int(v in ones) for v in values)
            for u in range(1, 1 << n):
                for b in range(2):
                    part = {v for x, v in enumerate(values) if bit(u, x) == b}
                    assert len(part) == len(w) >> (u in w)
                    assert (len(part & ones) & 1) == (u not in w or b == bit(u, lift))
            assert degree(table) == k
            yield w, lift, table


def port_test(n):
    """Test every port pair on every possible pair of lifts."""
    stats = [0, 0, 0]
    size = 1 << n
    for x, y in product(range(size), repeat=2):
        for a, b in product(range(4 * size), repeat=2):
            def port(p, s, z):
                return bit(p, z | (s << n) | (2 << n))

            def pair(p):
                return port(p, 0, x), port(p, 1, y)

            u, v = (size - 1) & a, (size - 1) & b
            r = len(span((u, v))).bit_length() - 1
            stats[r] += 1
            # Parameterize all points on the chosen cut and test the AND
            # without presupposing the formula for the affine replacement.
            l = 0
            if r == 2:
                p = next(p for p in (a, b, a ^ b) if pair(p)[0] == pair(p)[1])
                l = (size - 1) & p
            if r == 1:
                l = u or v
            assert bool(l) == bool(r)
            ans = []
            for s, origin in enumerate((x, y)):
                for z in range(size):
                    if bit(l, z) == 0:
                        ans.append(port(a, s, origin ^ z) & port(b, s, origin ^ z))
            assert degree(ans) <= 1
    return stats


def exhaustive(n):
    bases = spaces(n)
    images = list(odd_images(n, bases))
    size = 1 << n
    common, good_zero, hostile, checks = 0, 0, 0, 0
    for (w, x, p), (v, y, q) in product(images, repeat=2):
        union = span((*bases[w], *bases[v]))
        d = len(union).bit_length() - 1
        if degree(p + q) <= 1:
            assert d <= 1
        for u in range(1, size):
            # Rows on kernel of u live in the dual quotient.
            projected = {min(a, a ^ u) for a in union}
            assert len(projected) == len(union) >> (u in union)
            if u in w & v and bit(u, x ^ y):
                hostile += 1
        # Count offsets modulo ker(w)+ker(v) by their restriction to w ∩ v.
        good = set()
        for z in range(size):
            t = degree(p[i] & q[i ^ z] for i in range(size))
            checks += 1
            assert t <= d
            if t == d and (d or p[0] & q[z]):
                good.add(tuple(bit(u, z) for u in bases[w & v]))
                good_zero += int(z == 0)
        assert len(good) & 1
        common += int(bool((w & v) - {0}))
    assert 0 < good_zero < len(images) ** 2
    return len(bases), len(images), len(images) ** 2, common, hostile, checks, good_zero


def trials():
    rng = Random(36027)
    count = 0
    tight = 0
    for n in range(2, 8):
        size = 1 << n
        for g in range(n + 1):
            for _ in range(12):
                wires = [[bit(1 << i, z) for z in range(size)] for i in range(n)]
                wires.append([1] * size)

                def affine():
                    mask = rng.randrange(1 << len(wires))
                    return [sum(row[z] for i, row in enumerate(wires) if mask >> i & 1) & 1
                            for z in range(size)]

                for _ in range(g):
                    wires.append([x & y for x, y in zip(affine(), affine())])
                f = affine()
                for t in range(size):
                    d = degree(f[x] & f[x ^ t] for x in range(size))
                    assert d <= g + 1
                    tight += int(d == g + 1)
                    count += 1
    return count, tight


def controls():
    # Odd branches on three coordinates each, two shared. P and Q have
    # disjoint supports until translation. Their preferred plane pairs are 00,11.
    p = [int(x & 7 == 4) for x in range(16)]
    q = [int(x & 11 == 11) for x in range(16)]
    assert not any(a & b for a, b in zip(p, q))
    assert degree(p[x] & q[x ^ 3] for x in range(16)) == 4
    assert degree(p + q) == 4
    # Actual rank-one exception x(x+s). No constant cut on x works.
    assert [x & (x ^ s) for s in range(2) for x in range(2)] == [0, 1, 0, 0]
    for s, x, y, z in product(range(2), repeat=4):
        r = x & (x ^ s)
        # Two odd two-dimensional branches with incompatible x preferences.
        assert ((r ^ 1 ^ s) & (1 ^ y)) ^ ((x ^ r) & z) == (
            (x & z) if s else ((1 ^ x) & (1 ^ y)))
    # Even branch q = ab + cd, full use of all four inputs without a period.
    q = [int(x & 3 == 3) ^ int(x & 12 == 12) for x in range(16)]
    assert sum(q) == 6
    assert all(any(q[x] != q[x ^ t] for x in range(16)) for t in range(1, 16))
    for s, x in product(range(2), range(64)):
        a = int(x & 48 == 48)
        b = q[x & 15]
        assert a ^ (s & (a ^ b)) == (b if s else a)
    # Direct circuit and restriction of the grouped predicate (23).
    count = 0
    for m in range(1, 4):
        for mask in range(1 << (m - 1)):
            cuts = [0] + [i for i in range(1, m) if mask >> (i - 1) & 1] + [m]
            b = len(cuts) - 1
            assert sum(4 * (v - u) - 1 for u, v in zip(cuts, cuts[1:])) + b - 1 == 4*m - 1
            for x in range(1 << (4 * m)):
                for sel in range(1 << b):
                    out = expected = 1
                    for j, (u, v) in enumerate(zip(cuts, cuts[1:])):
                        s = sel >> j & 1
                        a = c = 1
                        for i in range(u, v):
                            z = x >> (4 * i)
                            a &= int(z & 3 != 3)
                            c &= int(z & 12 != 12)
                            expected &= int((z >> (2 * s)) & 3 != 3)
                        out &= a ^ (s & (a ^ c))
                    assert expected == out
                    count += 1
    return count


if __name__ == "__main__":
    print("directed checks and grouped inputs", controls())
    print("port checks by rank", port_test(3))
    print("spaces, images, ordered pairs, overlap, conflicts, shifts, good at zero", exhaustive(3))
    print("random circuit shifts and tight cases", trials())
