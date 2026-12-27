"""Independent finite checks for the two extraction branches. Python 3.10+."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, prod


def bit(j):
    return 1 << j


def sub(x, y):
    return not x & ~y


def bits(x):
    while x:
        i = x & -x
        yield i
        x ^= i


def positive_table(wires, fixed, target):
    """Tabulate an increasing truth table via two cofactors and a positive join."""
    if not wires:
        return 0, lambda s: target(fixed)
    i, *rest = wires
    left, off = positive_table(rest, fixed, target)
    right, on = positive_table(rest, fixed | i, target)
    return left + right + 2, lambda s: off(s) or (bool(s & i) and on(s))


def endpoints():
    # For an ordered false/true pair, one position is described by
    # (left low, left high, right low, right high) after raw complementation.
    kinds = [t for t in product((0, 1), repeat=4)
             if t[0] <= t[1] and t[2] >= t[3] and not (t[0] & t[2] or t[1] & t[3])]
    assert len(kinds) == 6
    counts, by_d, width = Counter(), Counter(), {}
    for m in range(1, 8):
        full = bit(m) - 1
        # Test every shape up to simultaneous permutation of label indices.
        ordered = 0
        for shape in combinations_with_replacement(kinds, m):
            ordered += factorial(m) // prod(factorial(t) for t in Counter(shape).values())
            lo, hi, qlo, qhi = [sum(bit(j) * v for j, v in enumerate(col))
                               for col in zip(*shape)]
            assert sub(lo, hi) and sub(qhi, qlo) and not (lo & qlo or hi & qhi)
            counts["shapes"] += 1
            # Cross-intersection of the true and false certificates forces
            # at least one index shared by the high left and low right words.
            if not hi & qlo:
                continue
            marker = next(bits(hi & qlo))
            assert (hi ^ lo) & marker and (qlo ^ qhi) & marker
            switches = list(bits(hi ^ lo))
            for a in range(1, m - 1):
                for b in range(1, m - a):
                    d = m - a - b - 1

                    # A valid system: short sets on both sides contain marker.
                    # Extend each test by accepting every oversize support.
                    def left(s):
                        return bool(s & marker) or s.bit_count() > a

                    def right(s):
                        return bool(s & marker) or s.bit_count() > b

                    assert left(hi) and right(qlo) and right(full ^ lo)
                    counts["budgeted shapes"] += 1
                    by_d[d] += 1
                    if right(qhi):
                        assert right(full ^ hi)
                    if right(full ^ hi) and not right(qhi):
                        counts["upper tests differ"] += 1
                    if left(lo):
                        assert lo.bit_count() >= a + 1
                    if right(full ^ hi):
                        assert hi.bit_count() <= a + d
                    if not (left(lo) and right(full ^ hi)):
                        continue
                    counts["two errors"] += 1
                    counts["both versions fail"] += right(qhi)
                    width[d] = max(width.get(d, 0), len(switches))
                    assert 1 <= len(switches) < d
                    size, circuit = positive_table(switches, lo, lambda s: bool(s & marker))
                    assert size <= bit(d)
                    for t in range(bit(len(switches))):
                        s = lo | sum(i for j, i in enumerate(switches) if t & bit(j))
                        assert circuit(s) == bool(s & marker)
                        counts["inside assignments"] += 1
        assert ordered == 6**m
        counts["ordered shapes represented"] += ordered
    assert by_d[0] and by_d[1]
    assert width == {2: 1, 3: 2, 4: 3}
    assert 0 < counts["both versions fail"] < counts["two errors"]
    print("endpoints", dict(counts), "per deficit", dict(by_d), "max widths", width)


def square():
    # Four two-bit words. The same input bit drives a mixed label and
    # contributes to the target. Two labels share the target's output.
    domain = tuple(product(range(4), repeat=4))
    counts = Counter()
    for f in (lambda t: t == 3, lambda t: t != 0, lambda t: bool(t & 1)):
        def answer(v):
            x, y, z, w = map(f, v)
            return (x and y) or (z and w)

        # a=b=1, d=4. Bits 0 and 1 are repeated, 2 and 3 constant,
        # 4 is mixed, and 5 and 6 never appear in P.
        def p(v):
            mixed = bool(((v[0] & v[2]) | v[3]) & 1)
            return (3 if answer(v) else 0) | 12 | (16 if mixed else 0)

        def qbar(v):
            return (0 if answer(v) else 1) | 32

        def test(s):
            return bool(s & 1) or s.bit_count() > 1

        assert [s for s in range(128) if s.bit_count() <= 1 and test(s)] == [1]
        for x in domain:
            s, t = p(x), qbar(x)
            assert not s & t and bool(s & 1) == answer(x) == (not (t & 1))
            assert test(s) and test(127 ^ s)
            assert (not test(t)) == answer(x)
            counts["raw"] += 1
            counts["strict"] += t != 127 ^ s
            for j in range(4):
                for raw in (1, 2):
                    y = x[:j] + (x[j] | raw,) + x[j+1:]
                    assert sub(s, p(y)) and sub(qbar(y), t)

        for w, u in product(range(4), repeat=2):
            if f(w) or not f(u):
                continue
            low = (w, 3, 0, 0)
            high = (w, 3, u, 3)
            assert not answer(low) and answer(high)
            assert test(p(low)) and test(127 ^ p(high)) and not test(qbar(high))
            wires = list(bits(p(high) ^ p(low)))
            assert len(wires) == 3
            cost, dec = positive_table(wires, p(low), lambda s: bool(s & 1))
            assert cost == 14 < 2**4
            counts["anchors"] += 1
            for z in range(4):
                mid = (w, 3, u, z)
                assert answer(mid) == f(z) == dec(p(mid))
                assert sub(p(low), p(mid)) and sub(p(mid), p(high))
                counts["free words"] += 1
    print("square", dict(counts))


def all_orders():
    # 1 = row rejects this false word. 2 = column accepts this true word.
    # 3 = both. Enumerate every legal deletion choice, including ties.
    counts = Counter()
    for marks in product((1, 2, 3), repeat=9):
        rows = [sum(bit(j) for j in range(3) if marks[3*i+j] & 1) for i in range(3)]
        cols = [sum(bit(i) for i in range(3) if marks[3*i+j] & 2) for j in range(3)]
        counts["tables"] += 1

        def visit(x, y, used_rows, used_cols):
            if x == 0 or y == 0:
                assert (used_rows | (used_cols << 3)).bit_count() <= 4
                if not y:
                    assert all(any(used_rows & bit(i) and rows[i] & j
                                   for i in range(3)) for j in (1, 2, 4))
                if not x:
                    assert all(any(used_cols & bit(j) and cols[j] & i
                                   for j in range(3)) for i in (1, 2, 4))
                counts["paths"] += 1
                counts["mixed"] += bool(used_rows and used_cols)
                return
            options = 0
            for i in range(3):
                yy = y & ~rows[i]
                if x & bit(i) and 2*yy.bit_count() <= y.bit_count():
                    visit(x, yy, used_rows | bit(i), used_cols)
                    options += 1
                xx = x & ~cols[i]
                if y & bit(i) and 2*xx.bit_count() <= x.bit_count():
                    visit(xx, y, used_rows, used_cols | bit(i))
                    options += 1
            assert options

        visit(7, 7, 0, 0)
    print("covers", dict(counts))


def controls():
    # a=b=1,d=1. The label 8 is absent from every right image.
    # A weakened check limited to short sets enabled somewhere is fooled.
    full = 15
    p, qbar = (6, 7), (1, 0)

    def u(s):
        return bool(s & 1) or s.bit_count() > 1

    def v(s):
        return bool(s & 9)

    left = [s for s in range(16) if s.bit_count() <= 1 and u(s)]
    right = [s for s in range(16) if s.bit_count() <= 1 and v(s)]
    assert left == [1] and right == [1, 8]
    assert all(i & j for i in left for j in right if any(sub(j, t) for t in qbar))
    assert not (1 & 8) and u(1) and v(8)
    assert not (p[0] & qbar[0] or p[1] & qbar[1])
    assert u(p[0]) and v(full ^ p[1]) and not v(qbar[1])
    assert (full ^ p[1]).bit_count() == 1  # the claimed upper error count fails
    # Without disjointness a single shared constant label covers both
    # signs and all short proofs meet, yet the bank cannot distinguish them.
    # Use a fresh pair of predicates here, each asking for the first bit.
    p_bad = q_bad = (1, 1)
    accepted = [i for i in range(8) if i.bit_count() <= 1 and i & 1]
    assert accepted == [1] and all(i & j for i in accepted for j in accepted)
    assert sub(accepted[0], p_bad[1]) and sub(accepted[0], q_bad[0])
    assert p_bad[0] == p_bad[1] and p_bad[0] & q_bad[0]
    print("controls passed")


if __name__ == "__main__":
    assert __debug__
    endpoints()
    square()
    all_orders()
    controls()
