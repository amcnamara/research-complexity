"""Finite incidence, reachability and rank checks for the signed matching test."""
from collections import Counter
from itertools import combinations, product


def shift(i, j, m):
    wraps, index = divmod(i + j, m)
    return index, (-1)**wraps


def literals(m):
    return [(bank, i, bit) for bank in "XZY" for i in range(m) for bit in (1, -1)]


def identify(label, j, m):
    bank, i, sign = label
    if bank == "Z":
        k, flip = shift(i, -j, m)
        return "X", k, flip * sign
    return label


def tight(labels, pin):
    # Independent check by all evaluations on only the touched variables.
    support = {label[:2] for label in labels}
    for signs in product((1, -1), repeat=len(support)):
        values = dict(zip(support, signs))
        hits = pin + sum(values[bank, i] == bit for bank, i, bit in labels)
        if hits not in (1, 2):
            return False
    return True


def valuation(d):
    assert d
    return (d & -d).bit_length() - 1


def channels(m, s, t):
    # Possible nonzero slots, allowing arbitrary values at every internal split.
    q = m.bit_length() - 1
    common = valuation((s - t) % m)
    assert (s >> common) % 2 != (t >> common) % 2
    other = set()
    for v in range(q):
        if v == common:
            continue
        stride = 2 << v
        for i in range(m):
            for l in range(m):
                if l == i or valuation((l - i) % m) != v:
                    continue
                other.add(("X", i, "X", l))
                other.add(("Z", i, "Z", l))
                for j in (s, t):
                    # High shifts can use any source on that same residue band.
                    other.add(("X", i, "Z", (l + j % stride) % m))
    return other


def check_masks(m):
    bins = {(s, t): channels(m, s, t) for s, t in combinations(range(m), 2)}
    counts = Counter()
    for pin in range(2):
        for size in range(5):
            for labels in combinations(literals(m), size):
                universal = tight(labels, pin)
                active = [j for j in range(m)
                          if tight([identify(a, j, m) for a in labels], pin)]
                if universal:
                    assert len(active) == m
                    counts["universal"] += 1
                    continue
                counts[len(active)] += 1
                assert len(active) <= 2
                if len(active) != 2:
                    continue
                assert pin == 0 and size == 3
                assert sorted(a[0] for a in labels) in (list("XXZ"), list("XZZ"))
                blocked = bins[tuple(active)]
                for a, b in combinations(labels, 2):
                    assert (*a[:2], *b[:2]) not in blocked
                    assert (*b[:2], *a[:2]) not in blocked
    print("masks", m, dict(counts))


def check_shifts(m):
    # A nonzero graph intersection would have a cycle with positive sign.
    for d in range(1, m):
        for i in range(m):
            x, s = i, 1
            for _ in range(m >> valuation(d)):
                x, sign = shift(x, d, m)
                s *= sign
            assert x == i and s == -1
    q = m.bit_length() - 1
    count = 0
    for i, l in combinations(range(m), 2):
        v = valuation((l - i) % m)
        stride = 2 << v
        for j in range(m):
            u, w = i, l
            su, sw = 1, 1
            for h in range(v + 1, q):
                if j & (1 << h):
                    u, a = shift(u, 1 << h, m)
                    w, b = shift(w, 1 << h, m)
                    su *= a
                    sw *= b
            assert (w - i) % stride == 1 << v
            assert (w - u) % stride == 1 << v
            u, a = shift(u, j % stride, m)
            w, b = shift(w, j % stride, m)
            assert (u, su * a) == shift(i, j, m) and (w, sw * b) == shift(l, j, m)
            count += 1
    print("shift products", m, count)


def check_pair_anchors(m):
    # Every graph X,Y to Z,Y vanishes on the designated tight triples.
    # These m^2 triples independently prescribe all Z,Y coordinates.
    count = 0
    for j, i, y in product(range(m), repeat=3):
        z, s = shift(i, j, m)
        labels = [("Z", z, 1), ("X", i, -s), ("Y", y, 1)]
        assert tight([identify(a, j, m) for a in labels], 0)
        for xval, yval in product((1, -1), repeat=2):
            hits = (xval == -s) + (s * xval == 1) + (yval == 1)
            assert hits == 1 + (yval == 1)
        count += 1
    print("matching equations", m, count)


if __name__ == "__main__":
    for n in (2, 4, 8, 16, 32):
        check_shifts(n)
        check_pair_anchors(n)
        if n <= 8:
            check_masks(n)
