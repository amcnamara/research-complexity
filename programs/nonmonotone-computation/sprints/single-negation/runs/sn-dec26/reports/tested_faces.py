"""Finite checks of positive face decisions and their assembly, no dependencies."""

from itertools import combinations, product


def bit(table, x):
    return (table >> x) & 1


def pack(test):
    return sum(int(bool(test(x))) << x for x in range(8))


def increasing(table):
    return all(not bit(table, x) or bit(table, x | (1 << i))
               for x in range(8) for i in range(3))


def faces():
    # A face changes two of the three raw coordinates. The other is fixed.
    for i, j in combinations(range(3), 2):
        e = (1 << i) | (1 << j)
        for a in (0, 7 ^ e):
            yield i, j, e, a


def predictions(g, i, j, e, a, tables):
    positive = set()
    dual = pack(lambda v: not bit(g, 7 ^ v))
    for u, v in product(tables, repeat=2):
        def prediction(x):
            z = (x & e) | a
            t = (bit(u, z) << i) | (bit(v, z) << j)
            y = a | (e ^ t)
            arg = t | ((7 ^ e) ^ a)
            assert bit(dual, arg) == 1 - bit(g, y)
            return bit(dual, arg)
        value = pack(prediction)
        assert increasing(value)
        positive.add(value)
    # Check two aggregations, including a real-weight comparison with tiny gap.
    aggregate = set()
    for u, v, w in product(positive, repeat=3):
        aggregate.add((u & v) | (u & w) | (v & w))
        total = 1 << 100
        aggregate.add(pack(lambda x: total * bit(u, x) + (total - 1) * bit(v, x)
                           + 2 * bit(w, x) > total))
    assert all(increasing(t) for t in aggregate)
    return aggregate


def check_faces():
    tables = [t for t in range(256) if increasing(t)]
    assert len(tables) == 20
    instances = pieces = 0
    for g in tables:
        choices = {(e, a): predictions(g, i, j, e, a, tables)
                   for i, j, e, a in faces()}
        for low, high in product(tables, repeat=2):
            f = low | (high & ~g)
            if low & ~high or not increasing(f):
                continue
            instances += 1
            # Cover the two different pivotal boundaries separately.
            winners = [x for x in range(8) if bit(f, x) and not bit(low, x)
                       and all(not bit(f, x ^ b) for b in (1, 2, 4) if x & b)]
            losers = [x for x in range(8) if not bit(f, x) and bit(high, x)
                      and all(bit(f, x | b) for b in (1, 2, 4) if not x & b)]
            pos, neg = low, high
            for (e, a), tests in choices.items():
                face = pack(lambda x: (x & ~e) == a)
                label = pack(lambda x: bit(f, (x & e) | a))
                for t in tests:
                    if (t ^ f) & (high ^ low) & face:
                        continue
                    local = pack(lambda x: bit(low | (t & high), (x & e) | a))
                    assert local == label
                    pieces += 1
                if any(bit(face, x) for x in winners):
                    pos |= label & pack(lambda x: x & a == a)
                if any(bit(face, x) for x in losers):
                    neg &= label | pack(lambda x: x & (7 ^ e ^ a))
            assert pos == neg == f
    print("Increasing sources", instances, "admissible local decisions", pieces)


def check_boundaries():
    # Two incomparable control settings support whole middle layers of pivots.
    from math import comb
    for m in range(2, 11):
        t = m // 2
        winners = losers = 0
        for z in range(1 << m):
            k = z.bit_count()
            for u, w in product((0, 1), repeat=2):
                a = (u and w) or ((u or w) and k >= t + 1)
                d = (u and w) or ((u or w) and k >= t)
                g = w or (u and k >= t + 1)
                f = a or (d and not g)
                assert f == ((u and w) or (u and k >= t) or (w and k >= t + 1))
                if k == t and u != w:
                    assert not a and d and f == u
                    winners += u
                    losers += w
        assert winners == losers == comb(m, t)
    print("Middle-layer controls passed through 10 data bits")


if __name__ == "__main__":
    check_faces()
    check_boundaries()
