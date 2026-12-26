"""Finite controls for the joint proof. Run with Python 3.12+, no packages."""
from collections import Counter, defaultdict
from itertools import product
from math import prod


def col(row, index):
    # Bits 0,1 of each stored row are the target. The three coefficient
    # pairs are those at the opposite site of this two-site instance.
    return (row >> (2 + 2*index)) & 3


def view(x, tag):
    def one(i):
        y = x[i] & 3
        for k in range(3):
            if tag[1-i] >> k & 1:
                y ^= col(x[i], k)
        return y
    return one(0), one(1)


def row_log(x, sites):
    return tuple((i, x[i] >> 2) for i in sorted(sites))


def put(table, key, value):
    assert table.setdefault(key, value) == value


def replay():
    # Three labels form a component around a central label of tag w.
    # Both proposals at the center use one row apiece. A failed check
    # still has a name. Labels on the left and right can also say null.
    w, left, right = (0, 0), (1, 1), (2, 2)
    read, dec, seen, signs = {}, {}, defaultdict(set), Counter()
    orders, sets = Counter(), set()
    for x in product(range(256), repeat=2):
        init = view(x, w)
        i, j = init[0] & 1, init[1] & 1
        p = left if col(x[i], 2) & 1 else w
        s = right if col(x[j], 2) & 2 else w
        vp, vs = view(x, p), view(x, s)
        key = p, s, init, vp, vs
        incoming, outgoing = vp[1] & 1, vs[0] & 1
        plus = int(p != w and col(x[incoming], 2) & 2 != 0)
        minus = int(s != w and col(x[outgoing], 2) & 1 != 0)
        signs[plus - minus] += 1
        for side, u, value in ((1, incoming, plus), (-1, outgoing, -minus)):
            sites = frozenset((i, j, u))
            sets.add(sites)
            put(read, (key, side, row_log(x, sites)), value)
        seen[key, frozenset((i, j, incoming)), frozenset((i, j, outgoing))].add(plus - minus)

        # One additional residual, two row reads. The address of each
        # later query depends on a previous answer. Repetitions are paid.
        if init[0] & 2:
            first = init[1] & 1
            a = (col(x[first], 0), 4)
            ans = view(x, a)
            order = "row, residual, row"
        else:
            a = (init[1], 4)
            ans = view(x, a)
            first = ans[0] & 1
            order = "residual, row, row"
        last = (ans[1] ^ col(x[first], 1)) & 1
        orders[order] += 1
        fields = (order, first, x[first] >> 2, a, ans, last, x[last] >> 2)
        put(dec, (init, a, ans, row_log(x, {first, last})), fields)
    assert sets == {frozenset({0}), frozenset({1}), frozenset({0, 1})}
    assert set(signs) == {-1, 0, 1} and len(orders) == 2
    flips = sum({-1, 1} <= values for values in seen.values())
    ambiguous = sum(len(values) > 1 for values in seen.values())
    assert flips and ambiguous
    print("two-site imbalance counts", sorted(signs.items()))
    print("signed and decoder records", len(read), len(dec))
    print("orders", sorted(orders.items()))
    print("address-only ambiguities and opposite signs", ambiguous, flips)


def tables(i):
    # Three old tags have a single bit at site 0, 1 or 2 respectively.
    # Fix all three old residuals to 01 in every row. Store only the
    # target and the three possibly relevant coefficient pairs.
    slots = [j for j in range(3) if j != i]
    out = Counter()
    for target in range(4):
        for pairs in product(range(4), repeat=len(slots)):
            coeff = dict(zip(slots, pairs))
            if all(target ^ coeff.get(j, 0) == 1 for j in range(3)):
                out[target] += 1
    return out


def conditioned():
    rows = [tables(i) for i in range(8)]
    assert rows[:3] == [{1: 1}]*3 and rows[3:] == [dict.fromkeys(range(4), 1)]*5
    # Reading rows 3 and 4 and fixing their coefficients to zero forces
    # their targets to 01. Other columns have constant multiplicity.
    for i in (3, 4):
        rows[i] = {1: 1}
    mass = Counter()
    for x in product(*rows):
        mult = prod(row[z] for row, z in zip(rows, x))
        valid = 0 not in x  # zero tag
        g = int(x[5] != 0)
        f = g - int(x[6] == 0)
        for name, value in (("all", 1), ("one", g), ("difference", f)):
            if value:
                mass[name, valid] += mult
    for name in ("all", "one", "difference"):
        print(name, "hits and mass", mass[name, True], mass[name, True] + mass[name, False])
    assert [mass[name, True] for name in ("all", "one", "difference")] == [27, 27, 27]
    assert [mass[name, False] for name in ("all", "one", "difference")] == [37, 21, 13]


def group_test():
    # d=3, a=b=2. Five groups of size five. Up to three tags
    # in a full assignment can be inside the initial span after erasure.
    for d in (3, 4):
        count = 0
        for loads in product(range(6), repeat=5):
            if sum(loads) <= d and sum(n >= 2 for n in loads) >= 2:
                count += 1
        print("budget, exceptional load vectors", d, count)
        assert count == (0 if d == 3 else 10)


def threshold(d):
    # For each first factor a, the smallest b is floor(d/a)+1.
    return min((a+3)*(d//a+4) for a in range(1, d+2))


def sliced_bound(s, n):
    return min((a+n+2)*(s//a+2**(n+1)) for a in range(1, s+2))


def passes(t, q, r, n):
    k = max(0, t-3*q-r-n-2)
    return 4**k <= 2**(n+1)*3**k


def bounds(t, q, r):
    old = next(n for n in range(t+1) if t < 2**(n+1)*(2*q+r+n+3))
    assert t >= threshold(3*q)
    for n in range(t+1):
        if passes(t, q, r, n):
            assert 2*t <= 6*q+2*r+7*n+8
            return old, n
    raise AssertionError


def comparisons():
    for q in range(256):
        d = 3*q
        assert threshold(d) <= 6*q+24
        for r in (0, 2, 17):
            assert 2*q+r < threshold(d) or bounds(2*q+r, q, r) == (0, 0)
    for t, q, r in ((16, 0, 0), (64, 2, 4), (256, 12, 16), (1024, 0, 0),
                    (1024, 64, 128), (1024, 128, 256), (1024, 0, 1020)):
        print("sites, q, r, threshold, prior and joint floors", t, q, r, threshold(3*q),
              *bounds(t, q, r))
    for t in (32, 128, 1024, 4096):
        for n in (0, 1):
            q0 = next(q for q in range(t) if threshold(3*q) > t or passes(t, q, 0, n))
            r0 = next(r for r in range(t+1) if passes(t, 0, r, n))
            s0 = next(s for s in range(t+1) if t < sliced_bound(s, n))
            q_min = max(q0, (s0+1)//2)
            r_min = max(r0, s0)
            print("sites, extra, sliced s, joint q, combined q, combined r",
                  t, n, s0, q0, q_min, r_min)
    for n in range(13):
        for s in range(512):
            # Check the upper comparison for the optimized threshold
            # by squaring only when the difference is positive.
            u = (n+3)*2**(n+1)
            lim = sliced_bound(s, n)
            assert s < lim <= u * (s+n+3) // (n+3)
            assert max(lim-s-u, 0)**2 <= 4*s*u


if __name__ == "__main__":
    replay()
    conditioned()
    group_test()
    comparisons()
