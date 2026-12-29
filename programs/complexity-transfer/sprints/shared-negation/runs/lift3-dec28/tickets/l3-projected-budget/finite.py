"""Finite truth-table checks only. No lifting or asymptotics are tested."""

from collections import Counter
from functools import cache
from itertools import permutations, product


def stars(word):
    """Three consecutive four-port lists in the triangle."""
    return [(word >> (4 * i)) & 15 for i in range(3)]


def encode(lists):
    return sum(s << (4 * i) for i, s in enumerate(lists))


def sub(x, y):
    return x & ~y == 0


def triangle():
    # The edges at vertex i are i and i+1 cyclically.
    vertices = range(3)
    bits = list(product(range(2), repeat=3))
    addresses = [tuple(b[i] + 2 * b[(i + 1) % 3] for i in vertices) for b in bits]
    rows = [encode([1 << s for s in st]) for st in addresses]
    columns = []
    for tables in product(range(4), repeat=3):
        columns.append(encode([
            sum(1 << s for s in range(4)
                if ((tables[i] >> (s & 1)) ^ (tables[(i + 1) % 3] >> (s >> 1))) & 1
                == (i == 0))
            for i in vertices]))
    hull, direction = {}, {}
    for mask in range(16):
        l = {s for s in range(4) if (mask >> s) & 1}
        hull[mask] = {x ^ y ^ z for x, y, z in product(l, repeat=3)}
        direction[mask] = {0} | {x ^ y for x, y in product(l, repeat=2)}
    regions = [set(pair) for pair in ((0, 1), (0, 2), (1, 2))]
    # One forced edge at a, optional matching bit at b, zero elsewhere.
    yes, no = [], []
    for a, b in permutations(vertices, 2):
        edge, = {a, (a + 1) % 3} & {b, (b + 1) % 3}
        lists = [1, 1, 1]
        lists[a] = 1 << (1 if a == edge else 2)
        no.append(encode(lists))
        lists[b] |= 1 << (1 if b == edge else 2)
        yes.append(encode(lists))
    counts = Counter()
    for word in range(1 << 12):
        s = stars(word)
        u = any(sub(row, word) for row in rows)
        v = any(sub(word, col) for col in columns)
        ustar = any(sub(y, word) for y in yes)
        vstar = any(sub(word, n) for n in no)
        assert not (u and v)
        assert (not ustar or u) and (not vstar or v)
        plus = all(any(all(z[i] in hull[s[i]] for i in region) for z in addresses)
                   for region in regions)
        minus = all(any(
            z[a] in hull[s[a]] and
            all(z[i] in direction[s[i]] for i in region if i != a) and
            all(z[i] == 0 for i in vertices if i not in region)
            for region in regions if a in region for z in addresses)
            for a in vertices)
        assert (not u or plus) and (not vstar or not plus)
        assert (not ustar or minus) and (not v or not minus)
        if word == encode([4, 2, 1]):
            # The first two vertices agree, but neither can change
            # the other's forced star by a nonzero direction.
            assert u and plus and not minus
        counts.update(dict(U=u, V=v, projected_up=ustar, projected_down=vstar,
                           accepted_outside_U=minus and not u,
                           missed_V=plus and v))
    assert counts["accepted_outside_U"] and counts["missed_V"]
    print("triangle, 4096 words", dict(counts))


def socket_slice():
    # Four sockets on a cycle, two cell labels, four permissions per socket.
    labels = list(product(range(2), repeat=4))
    seen = {mask: [set(), set()] for mask in range(15)}
    for b in labels:
        permitted = [tuple(z for z in range(4) if (z.bit_count() % 2) == bit)
                     for bit in b]
        assert all(len(p) == 2 for p in permitted)
        works = False
        for selections in product(range(4), repeat=4):
            if selections[0].bit_count() % 2 != 1:
                continue
            old = [[z for j, z in enumerate(p) if (m >> j) & 1]
                   for p, m in zip(permitted, selections)]
            if all((sum(z >> 1 == t for z in old[i]) +
                    sum(z % 2 == t for z in old[(i + 1) % 4])) % 2 == 0
                   for i in range(4) for t in range(2)):
                assert all(len(local) == 1 for local in old)
                works = True
        assert works == (sum(b) % 2 == 0)
        for mask, partial in seen.items():
            partial[works].add(tuple(b[i] for i in range(4) if mask >> i & 1))
    for mask, (negative, positive) in seen.items():
        assert negative == positive and len(positive) == 1 << mask.bit_count()
    print("socket parity, 16 profiles, all 15 proper observations have both labels")


def flags(weight, width, n):
    m = 1 + n // width
    k = (m - 1).bit_length()
    active = [True]
    transcript = 0
    for depth in range(k):
        bit = any(live and weight >= ((2 * i + 1) << (k - depth - 1)) * width
                  for i, live in enumerate(active))
        lower = not bit
        transcript = 2 * transcript + bit
        active = [live and side for live in active for side in (lower, bit)]
    assert sum(active) == 1 and active[weight // width]
    assert transcript == weight // width
    return active[:m]


def clipping():
    # All increasing four-bit tables. Signed implementation is exact-pattern DNF.
    words = range(16)
    tables, checks = 0, 0
    for table in range(1 << 16):
        if any((table >> x) & 1 and not (table >> (x | (1 << j))) & 1
               for x in words for j in range(4)):
            continue
        tables += 1
        patterns = [p for p in words if (table >> p) & 1]
        for x, width in product(words, range(1, 8)):
            answer = (table >> x) & 1

            @cache
            def cut(j, cleared):
                z = x & ~cleared
                if z.bit_count() < j - width:
                    return False
                if z.bit_count() >= j - cleared.bit_count():
                    return True
                assert cleared.bit_count() < width
                negative = cleared | sum(1 << i for i in range(4)
                                         if not (cleared >> i) & 1 and
                                         cut(j, cleared | (1 << i)))
                return any(sub(p, z) and sub(15 ^ p, negative) for p in patterns)

            unary = [cut(j, 0) for j in range(1, 5 + width)]
            expected = x.bit_count() + width * answer
            assert unary == [j <= expected for j in range(1, 5 + width)]
            for exterior in range(6):
                live = flags(x.bit_count() + exterior, width, 9)
                got = any(on and sum(unary) + exterior >= (r + 1) * width
                          for r, on in enumerate(live))
                assert got == answer
                checks += 1
    assert tables == 168 and checks == 112896
    print("clipping,", tables, "increasing tables,", checks, "output comparisons")


if __name__ == "__main__":
    triangle()
    socket_slice()
    clipping()
