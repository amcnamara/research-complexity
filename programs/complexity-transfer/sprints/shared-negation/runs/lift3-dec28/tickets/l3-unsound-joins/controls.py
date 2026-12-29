"""Small structural controls. The physical graph embedding is a hand argument."""
from itertools import product, combinations
from math import prod


def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def rails(labels):
    return sum(1 << (2*i+value) for i, value in enumerate(labels))


def triangle():
    edges = [(0, 1), (1, 2), (2, 0)]
    designated = rails([0]*3)
    neg = []
    for x in range(8):
        a = bits(x, 3)
        neg.append(rails(a + [a[i] ^ a[j] for i, j in edges]))
    triples = doubles = 0
    for chosen in combinations(range(12), 6):
        mask = sum(1 << i for i in chosen)
        if any((mask >> (2*i)) & 3 == 3 for i in range(6)):
            doubles += 1
            assert mask not in neg
        else:
            a = bits(mask, 12)[1::2]
            if any(a[u] ^ a[v] != a[j+3] for j, (u, v) in enumerate(edges)):
                triples += 1
                assert mask not in neg
            else:
                assert mask in neg
    cuts = crosses = must_pass = 0
    for side in range(1 << 12):
        if (side & designated).bit_count() not in (1, 2):
            continue
        cuts += 1
        where = bits(side, 12)[::2]
        forced = 0
        for j, (u, v) in enumerate(edges):
            if where[u] != where[v]:
                forced |= 1 << (u if where[u] != where[3+j] else v)
        assert forced != 0
        for x, y in product(range(8), repeat=2):
            if (neg[x] & side).bit_count() != (neg[y] & side).bit_count():
                continue
            mix = (neg[x] & side) | (neg[y] & ~side)
            assert mix.bit_count() == 6
            crosses += 1
            if forced & (x ^ y):
                assert mix not in neg
                must_pass += 1
    print("triangle doubles, triples, cuts, ordered equal-count crosses, forced positives",
          doubles, triples, cuts, crosses, must_pass)


def layer_pairs():
    def z(a, l):
        return (a & 1) ^ ((a >> 1) & l)
    probs = []
    for a, b in combinations(range(4), 2):
        # Counts of retained cases out of the eight equally likely (pair, bit) settings.
        probs.append(sum(v in (a, b) and z(a, l) != z(b, l)
                         for v, l in product(range(4), range(2))))
    assert min(probs) == 2
    boxes = 0
    for d, width in product((2, 3), (1, 2)):
        words = tuple(product(range(1 << width), repeat=d))

        def phase(x):
            val = sum(all((row >> j) & 1 for row in x) for j in range(width))
            # Include terms of lower degree missing different rows.
            val += sum((sum(x[:i]+x[i+1:]) + i).bit_count() for i in range(d))
            return (-1) ** val

        values = {x: phase(x) for x in words}
        total = 0
        corners = tuple(product((0, 1), repeat=d))
        for x, y in product(words, repeat=2):
            box = prod(values[tuple((x, y)[e][i] for i, e in enumerate(c))]
                       for c in corners)
            different = (1 << width)-1
            for u, v in zip(x, y):
                different &= u ^ v
            assert box == (-1) ** different.bit_count()
            total += box
            boxes += 1
        assert total * (1 << d)**width == len(words)**2 * ((1 << d)-2)**width
    print("exposure counts / 8", probs, "differenced boxes", boxes)


def partial():
    # A two-site chain, one optional pair. Data layout per site is four pair
    # permissions followed by two possible auxiliary coefficients.
    def possible(mask, n):
        return [a for a in range(n) if (mask >> a) & 1]

    def raw(mask):
        groups = (mask & 15, (mask >> 4) & 3, (mask >> 6) & 15,
                  (mask >> 10) & 3, (mask >> 12) & 3)
        double = any(g.bit_count() >= 2 for g in groups)
        zero, one = False, True
        for g, l in (groups[:2], groups[2:4]):
            a0, a1 = zero or (one and bool(g & 5)), one and bool(g & 10)
            c0, c1 = zero or (one and bool(g & 3)), one and bool(g & 12)
            v0, v1 = c0 or (c1 and bool(l & 1)), c1 and bool(l & 2)
            zero, one = (a0 and v0) or (a1 and v1), (a0 and v1) or (a1 and v0)
        yes = double or one
        checks = tuple(bool(groups[4] & (1 << (i ^ 1))) or yes for i in range(2))
        assert all(checks) == yes
        return groups, yes

    def direct(g):
        live = {1}
        for a, l in (g[:2], g[2:4]):
            rel = [(0, 0, 0)] + [(1, t & 1, t >> 1) for t in possible(a, 4)]
            mult = [(0, 0)] + [(1, t) for t in possible(l, 2)]
            live = {b ^ e for s, b, c in rel for v, e in mult if s in live and v == c}
        return 1 in live or (g[4] == 3 and bool(live))

    defined = complete = fail = 0
    for mask in range(1 << 14):
        g, y = raw(mask)
        if all(t.bit_count() <= 1 for t in g):
            assert y == direct(g)
            defined += 1
            if all(g):
                complete += 1
                fail += not y
        else:
            assert y
        for i in range(14):
            if y:
                assert raw(mask | (1 << i))[1]
    print("chain masks, at most one per group, complete, rejected",
          1 << 14, defined, complete, fail)


if __name__ == "__main__":
    triangle()
    layer_pairs()
    partial()
