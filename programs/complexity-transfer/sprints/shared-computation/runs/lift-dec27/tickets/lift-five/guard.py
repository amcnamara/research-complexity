"""Finite checks for the guard proof. Edge labels name state pairs,
not literal polarities. All tests concern the structural maps only.
"""
from collections import Counter, defaultdict
from itertools import product

BITS = (0, 1)


def partitions(n):
    """Position partitions up to renaming, as restricted growth strings."""
    if n == 0:
        yield ()
        return
    for seq in partitions(n - 1):
        for i in range(max(seq, default=-1) + 2):
            yield seq + (i,)


def descent(m, d):
    """Interior states for descent at edge d, numbered from zero."""
    return tuple(int(i < d) for i in range(m - 1))


def drops(x, block):
    path = (x,) + block + (1 - x,)
    return tuple(i for i, (a, b) in enumerate(zip(path, path[1:])) if a and not b)


def local_maps():
    for length in (4, 6, 8, 12):
        for i in range(length):
            assert drops(1, descent(length, i)) == (i,)
            # On a path 0 -> 1 the two constant interiors differ on every edge.
            blocks = [(0,) + (b,) * (length - 1) + (1,) for b in BITS]
            assert blocks[0][i:i+2] != blocks[1][i:i+2]
    for r in (4, 6):
        checked = 0
        for m, n in ((r, 2*r), (2*r, r)):
            for left in product(BITS, repeat=m):
                root = int(any(left))
                L = descent(m, left.index(1)) if root else (0,) * (m-1)
                assert all(left[i] for i in drops(root, L))
                for right in product(BITS, repeat=n):
                    R = descent(n, right.index(1) if any(right) else 0)
                    fail = any(not right[i] for i in drops(1-root, R))
                    assert fail == (not any(left) and not any(right))
                    checked += 1
        print("one-sided fillings", r, checked)


def signatures():
    """All guard-side count patterns for up to five list entries.
    Positions may repeat their tested share and the requested bit.
    Arms do not enter the counting argument. An opposite cut can
    never use a share of the active edge's logical bit.
    """
    out = Counter()
    for size in range(6):
        for names in partitions(size):
            t = max(names, default=-1) + 1
            for owners in partitions(t):
                pins = Counter(owners)
                if max(pins.values(), default=0) > 4:
                    continue
                for wanted in product(BITS, repeat=size):
                    counts = [Counter() for _ in range(t)]
                    for s, b in zip(names, wanted):
                        counts[s][b] += 1
                    if 4 in pins.values():
                        v = max(pins, key=pins.get)
                        doubles = [i for i, c in enumerate(counts) if c[0] and c[1]]
                        free = doubles[0] if doubles else next(
                            i for i, c in enumerate(counts)
                            if owners[i] == v and sum(c.values()) == 1)
                        assert owners[free] == v and max(counts[free].values()) == 1
                        assert all(i == free or not min(c[0], c[1])
                                   for i, c in enumerate(counts))
                        assert max((n for w, n in pins.items() if w != v),
                                   default=0) + sum(counts[free].values()) <= 3
                        out["four tested"] += 1
                        continue
                    live = [i for i, c in enumerate(counts)
                            for _ in range(min(c[0], c[1]))]
                    a = len(live)
                    assert a <= 2 and t + a <= 5
                    if not a:
                        out["none"] += 1
                        continue
                    if a == 1:
                        saturated = [i for i in pins if pins[i] == 3
                                     and i != owners[live[0]]]
                        if saturated:
                            assert t == 4 and len(saturated) == 1
                            assert counts[live[0]] == Counter({0: 1, 1: 1})
                            out["one, saturated"] += 1
                        else:
                            out["one, spare"] += 1
                        continue
                    # A cut opposite each active edge fits if groups differ.
                    for v in pins:
                        assert pins[v] + sum(owners[i] != v for i in live) <= 3
                    if max(pins.values()) == 3:
                        assert len(set(live)) == 2
                        assert all(counts[i] == Counter({0: 1, 1: 1}) for i in live)
                        out["two, saturated"] += 1
                    else:
                        if len(set(live)) == 2:
                            assert any(counts[i] == Counter({0: 1, 1: 1}) for i in live)
                        out["two, spare"] += 1
    print("request signatures", sum(out.values()), dict(sorted(out.items())))


def switch():
    """Opposite requests, arbitrary repeats of a group and edge.
    One guard literal can have a different sign in each group.
    """
    tested = repairs = 0
    for n in (4, 5):
        # The two distinct shares with positive minima have counts
        # (2,2), (2,2)+unrelated, or (2,3), up to exchange.
        names = (0, 0) + (1,) * (n-2)
        want = (0, 1, 0, 1) + (0,) * (n-4)
        for group in partitions(n):
            keys = sorted(set(zip(group, names)))
            for signs in product(BITS, repeat=len(keys)):
                true = dict(zip(keys, signs))

                def active(x):
                    return [i for i in range(n) if want[i] == x[names[i]]]

                def bad(x):
                    load = defaultdict(int)
                    for i in active(x):
                        key = (group[i], names[i])
                        if true[key] != x[names[i]]:
                            load[group[i]] += 1
                    return max(load.values(), default=0) > 1

                x = [0, 1]
                tested += 1
                assert len(active(x)) == 2
                if bad(x):
                    repairs += 1
                    x[0] = 1
                    assert len(active(x)) == 2 and not bad(x)
    print("two-guard switches", tested, "bad initial choices repaired", repairs)


def joint():
    # Fano plane with one line removed. The other six lines
    # pair the four interior vertices in the three perfect matchings.
    scopes = [(i, 3+a, 3+b) for i, pairs in enumerate(
        (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))))
        for a, b in pairs]
    rows = []
    for x in product(BITS, repeat=7):
        values = [tuple(x[j] for j in s) for s in scopes]
        if all(len(set(v)) == 2 for v in values):
            rows.append(values)
            assert x[0] == x[1] == x[2]
            assert sum(b == x[0] for b in x[3:]) <= 1
            assert any(v[0] != v[1] == v[2] for v in values[:2])
    assert len(rows) == 10
    assert all(len(set(col)) == 6 for col in zip(*rows))
    print("six NAE scopes, ten joint rows, covered by four tuples")


if __name__ == "__main__":
    local_maps()
    signatures()
    switch()
    joint()
