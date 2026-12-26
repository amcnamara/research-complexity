"""Finite checks for ordered.md. Use Python 3.10+ with assertions enabled."""
from itertools import product


def guard(rules, x, tail):
    for high, bits in rules:
        if (x & bits) == (bits if high else 0):
            return high
    return tail


def sweep(rules, x, low, high):
    a, b = low(x), high(x)
    for accept, bits in reversed(rules):
        if accept:
            z = low(x | bits)
            a, b = a and z, b and z
        else:
            z = high(x & ~bits)
            a, b = a or z, b or z
    return a, b


def small():
    # All increasing tables on three bits. A <= f <= B.
    edges = [(x, x | (1 << i)) for x in range(8) for i in range(3)]
    tables = [tuple(bool(m & (1 << x)) for x in range(8)) for m in range(256)]
    inc = [v for v in tables if all(v[x] <= v[y] for x, y in edges)]
    checked = differing = 0
    rulesets = list(product(product((False, True), range(1, 8)), repeat=2))
    for a, b, g in product(inc, repeat=3):
        if any(u > v for u, v in zip(a, b)):
            continue
        f = tuple(u or (v and not w) for u, v, w in zip(a, b, g))
        if f not in inc or a == b:
            continue
        for rules in rulesets:
            # The first match must agree only at live points. At a
            # live miss the last test must equal g. Else it is free.
            matches = [guard(rules, x, None) for x in range(8)]
            if any(a[x] != b[x] and m is not None and m != g[x]
                   for x, m in enumerate(matches)):
                continue
            for x, m in enumerate(matches):
                lo, hi = sweep(rules, x, a.__getitem__, b.__getitem__)
                for t in (False, True):
                    if m is None and a[x] != b[x] and t != g[x]:
                        continue
                    assert lo <= hi and (lo or (hi and not t)) == f[x]
                    checked += 1
                    differing += guard(rules, x, t) != g[x]
    assert differing
    print("Three-bit point tests, including off-live differences:", checked, differing)


def blocks(d):
    # Four local bits numbered from the low end. 12=3, 34=12.
    rules = [(sign, 3 << (4*i)) for i in range(d) for sign in (True, False)]
    rules += [(True, 3 << (4*d)), (True, 12 << (4*d)),
              (False, 10 << (4*d)), (False, 5 << (4*d))]
    counters = [0, 0, 0]
    for x in range(1 << (4*(d+1))):
        weights = [((x >> (4*i)) & 15).bit_count() for i in range(d+1)]
        bad = max(weights) > 2
        full = min(weights) >= 2
        for a, b, t in product((False, True), repeat=3):
            if a > b:
                continue
            # Compute both branches on the actual modified word.
            def left(y):
                return a or any(((y >> (4*i)) & 15).bit_count() > 2 for i in range(d+1))

            def right(y):
                return left(y) or (b and all(((y >> (4*i)) & 15).bit_count() >= 2
                                              for i in range(d+1)))

            out = bad or a or (full and b and not guard(rules, x, t))
            l, h = sweep(rules, x, left, right)
            assert l <= h and (l or (h and not t)) == out
            counters[0] += 1
            if not bad and full:
                counters[1] += 1
                if all(((x >> (4*i)) & 15) == 5 for i in range(d)) and x >> (4*d) == 9:
                    assert out == (a or (b and not t))
                    counters[2] += 1
    print("Blocks, sweep cases, valid cases, terminal controls:", d, *counters)


def obstruction(d):
    # For each pair of contexts and each two rows of equal color,
    # find a live word of the opposite color in their common cone.
    contexts = [sum(x << (4*i) for i, x in enumerate(w))
                for w in product((5, 10), repeat=d)]
    prefix = [(sign, 3 << (4*i)) for i in range(d) for sign in (True, False)]
    assert 3 + 12 == 5 + 10 and 3 & 12 == 5 & 10 == 0
    count = 0
    for i, u in enumerate(contexts):
        for v in contexts[:i]:
            k = next(j for j in range(d) if ((u ^ v) >> (4*j)) & 15)
            for hit, pair in ((True, (3, 12)), (False, (5, 10))):
                for a, b in product(pair, repeat=2):
                    x, y = u | (a << (4*d)), v | (b << (4*d))
                    z = (x & ~(15 << (4*k))) | ((12 if hit else 3) << (4*k))
                    assert all(((z >> (4*j)) & 15).bit_count() == 2 for j in range(d+1))
                    assert (x & y & ~z == 0) if hit else (z & ~(x | y) == 0)
                    assert guard(prefix, z, None) == (not hit)
                    count += 1
    print("Prefix blocks, common-cone tests:", d, count)


if __name__ == "__main__":
    small()
    for size in (1, 2):
        blocks(size)
    for size in range(1, 8):
        obstruction(size)
