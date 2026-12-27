"""Truth checks for fixed displayed families. No minimization or circuit search."""
from itertools import combinations, product
from collections import Counter


def bits(n):
    return product((0, 1), repeat=n)


def graph(x, y, d, ab, *, guard=False, subset=()):
    gates = [(x if j not in subset else 0) | a for j, (a, _) in enumerate(ab)]
    body = int(any(g & b for g, (_, b) in zip(gates, ab)))
    return (y | d) & ((1 - y) | (0 if guard else x)) & body


def second(x, y, d, ab):
    live = any(b for _, b in ab)
    joint = any(a and b for a, b in ab)
    return (y | d) & ((x & live) | ((1 - y) & joint))


def seven(z):
    x, y, d, a, b, r, s = z
    return graph(x, y, d, ((a, b), (r, s)))


def base():
    table = {z: seven(z) for z in bits(7)}
    residuals = Counter()
    for i, j in combinations(range(7), 2):
        records = {tuple(v for z, v in table.items() if (z[i], z[j]) == sel)
                   for sel in bits(2)}
        assert all(len(row) == 32 for row in records)
        assert len(records) >= 3
        residuals[len(records)] += 1
    print('residual counts for the 21 pairs', sorted(residuals.items()))
    conflict = 0
    for x, b in bits(2):
        assert seven((x, 0, 1, 0, b, 0, 0)) == (x & b)
        assert seven((x, 0, 1, 1, b, 0, 1)) == (x | b)
        y, d = x, b
        assert seven((b, y, 0, 1, 1, 0, 0)) == (y & b)
        assert seven((b, y, 1, 1, 1, 0, 0)) == ((1-y) | b)
        assert seven((1, y, d, 1, 1, 0, 0)) == (y | d)
        assert seven((0, y, d, 1, 1, 0, 0)) == ((1-y) & d)
        assert seven((1, y, 0, 0, b, 0, 0)) == (y & b)
        assert seven((0, y, 1, 1, b, 0, 0)) == ((1-y) & b)
        conflict += 8
    print('conflicting signs or operations, individual entries', conflict)
    # Even if all private variables are conveyed together through the
    # second fork, test the whole group, not merely its pairs.
    possible = []
    cases = 0
    for h in range(7):
        rest = sorted(set(range(7))-{h})
        for k in range(1, 7):
            for group in combinations(rest, k):
                private = set(group)
                both = private | {h}
                if 1 not in both or (0 not in both and not {4, 6} <= both):
                    continue
                if any({i, j} <= private for i, j in
                       ((0, 4), (0, 6), (1, 0), (1, 2), (1, 4), (1, 6))):
                    continue
                cases += 1
                counts = []
                for value in (0, 1):
                    records = {tuple(v for z, v in table.items()
                                     if z[h] == value and
                                     tuple(z[i] for i in group) == sel)
                               for sel in bits(k)}
                    counts.append(len(records))
                if max(counts) <= 2:
                    possible.append((h, group))
    assert possible == [(0, (1,)), (1, (0,))]
    print('fork groups after conflict filter', cases, 'surviving', possible)


def comparison():
    for width in range(2, 6):
        pairs = [tuple(zip(z[::2], z[1::2])) for z in bits(2*width)]
        for x, y, d in bits(3):
            for ab in pairs:
                assert graph(x, y, d, ab) == second(x, y, d, ab)
        records = set()
        for mask in bits(width):
            uses = {j for j, b in enumerate(mask) if b}
            for x, y in bits(2):
                word = tuple(graph(x, y, 0, ab, subset=uses) for ab in pairs)
                if x and y:
                    records.add(word)
                else:
                    assert not any(word)
                assert not any(graph(x, y, 0, ab, subset=uses, guard=True)
                               for ab in pairs)
        assert len(records) == 2**width
        print('pairs', width, 'distinct tables', len(records), 'with guard', 1)


def scratch():
    # Append operations by substituting into the raw input of a prefix.
    count = 0
    for r, lit, prefix, old, first in bits(5):
        def prev(bit):
            return first | old | (prefix & bit)
        one = lambda bit: prev(1-bit)
        two = lambda bit: one(bit | lit)
        three = lambda bit: two(1-bit)
        assert three(r) == prev(r & (1-lit))
        for val, lo, tail in ((prev(r), prev(0), r), (one(r), one(1), 1-r),
                              (two(r), two(1), 1-(r | lit)),
                              (three(r), three(0), r & (1-lit))):
            assert val == (lo | (prefix & tail))
            count += 1
    print('pending-term recoveries', count)


if __name__ == '__main__':
    base()
    comparison()
    scratch()
