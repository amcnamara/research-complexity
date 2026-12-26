"""Small exhaustive controls for the guard and the colored block lift."""

from itertools import combinations, combinations_with_replacement
from math import comb


def subset(s, x):
    return s & x == s


def bits(n):
    return range(1 << n)


def ones(x):
    while x:
        low = x & -x
        yield low
        x ^= low


def increasing(n):
    """Truth tables for all increasing bits. Index by the input mask."""
    if not n:
        return [0, 1]
    prev = increasing(n - 1)
    return [lo | hi << (1 << (n - 1)) for lo in prev for hi in prev if subset(lo, hi)]


def conflicts(z, m):
    return [j for j in range(m) if subset(3 << (2 * j), z)]


def graph_controls():
    words = 0
    edges = list(combinations_with_replacement(range(3), 2))
    for chosen in bits(len(edges)):
        labels = [e for j, e in enumerate(edges) if chosen >> j & 1]
        for ports in bits(2 * len(labels)):
            active = conflicts(ports, len(labels))
            for raw in bits(3):
                data = raw
                enc = 0
                for j, edge in enumerate(labels):
                    for k, i in enumerate(edge):
                        bit = 1 << (2 * j + k)
                        if not ports & bit:
                            data &= ~(1 << i)
                        if raw >> i & 1:
                            enc |= bit
                for j in active:
                    for i in labels[j]:
                        data |= 1 << i
                assert any(data >> i & data >> k & 1 for i, k in labels) == bool(active)
                if ports == enc:
                    assert data == raw
                words += 1
    return words


def cells_for(b, a, t):
    labels, cells = [], []
    for r in range(a, t):
        groups = []
        for x in bits(b):
            if x.bit_count() != r:
                continue
            for group in groups:
                if all((x | y).bit_count() >= t for y in group):
                    group.append(x)
                    break
            else:
                groups.append([x])
        assert len(groups) <= sum(comb(b, j) ** 2 for j in range(t - a))
        for group in groups:
            cells.append((r, group))
            labels.extend(combinations(group, 2))
    labels.extend((x, x) for x in bits(b) if x.bit_count() == t)
    assert len(labels) <= 4**b + 2**b
    return cells, labels


def lift_controls(b):
    # A table entry is a vector of answers, one bit for each possible
    # increasing seed on the block plus one extra data coordinate.
    tables = increasing(b + 1)
    all_yes = (1 << len(tables)) - 1
    truth = [sum(((f >> i) & 1) << j for j, f in enumerate(tables)) for i in bits(b + 1)]
    raw_mask = (1 << b) - 1
    words = 0
    for a, t in combinations(range(b + 1), 2):
        parent = [v if (i & raw_mask).bit_count() >= a else 0 for i, v in enumerate(truth)]
        cells, labels = cells_for(b, a, t)
        m = len(labels)
        offset = b + 1
        needs = [0] * (1 << b)
        for j, pair in enumerate(labels):
            for k, support in enumerate(pair):
                needs[support] |= 1 << (2 * j + k)
        out, high_branch, low_branch = [], [], []
        for ports in bits(2 * m):
            active = conflicts(ports, m)
            added = 0
            for j in active:
                added |= labels[j][0] | labels[j][1]
            assert not active or added.bit_count() >= t
            for raw in bits(offset):
                x = raw & raw_mask
                rest = raw ^ x
                upper = parent[raw | added] if (x | added).bit_count() >= t else 0
                lower = 0
                for r, group in cells:
                    count, union = 0, 0
                    for support in group:
                        if subset(support, x) and subset(needs[support], ports):
                            count += 1
                            union |= support
                    if not active:
                        assert count <= 1
                    if count:
                        weight = union.bit_count()
                        lower |= (all_yes if weight > r else
                                  parent[rest | union] if weight == r else 0)
                high_branch.append(upper)
                low_branch.append(upper | lower)
                out.append(upper if active else upper | lower)
        words += len(out)
        for raw in bits(offset):
            enc = sum(1 << (2 * j + k) for j, pair in enumerate(labels)
                      for k, support in enumerate(pair) if subset(support, raw))
            assert bool(conflicts(enc, m)) == ((raw & raw_mask).bit_count() >= t)
            assert out[raw | enc << offset] == parent[raw]
        for z, value in enumerate(out):
            for bit in ones(z):
                assert subset(out[z ^ bit], value)
                assert subset(high_branch[z ^ bit], high_branch[z])
                assert subset(low_branch[z ^ bit], low_branch[z])
            forced = low_branch[z]
            for j in range(m):
                forced &= high_branch[z | 3 << (offset + 2 * j)]
            assert forced == value
    return len(tables), words


def layer_paths(b, d):
    """One-block path accounting, including the last upper child."""
    assert b % d == 0
    settled = {}
    for a in range(0, b, d):
        cells, _ = cells_for(b, a, a + d)
        for r in range(a, a + d):
            assert r not in settled
            settled[r] = (a // d + 1, sum(weight == r for weight, _ in cells))
    settled[b] = (b // d, 1)
    assert set(settled) == set(range(b + 1))
    for weight in range(b + 1):
        depth, multiplicity = settled[weight]
        assert depth <= b // d
        assert 1 <= multiplicity <= sum(comb(b, j) ** 2 for j in range(d))
        for actual in range(b + 1):
            for answer in (0, 1):
                current = answer
                for split in range(d, b + 1, d):
                    if weight < split:
                        current = actual > weight or (actual == weight and current)
                        break
                    current = current and actual >= split
                assert current == (actual > weight or (actual == weight and answer))


def adverse_control():
    # Illegally merge two weight-one cells at t=3, without their shared
    # pair. With P=0 and both singletons tagged, their union triggers L_1.
    group = (1, 2)
    raw = 3
    read = 0
    for support in group:
        if subset(support, raw):
            read |= support
    lower = read.bit_count() > 1
    upper = False
    values = [upper or (lower and not conflicts(z, 1)) for z in (0, 3)]
    assert values == [True, False]
    # Adding a pair for them instead would trigger the guard too early.
    assert (group[0] | group[1]).bit_count() < 3


if __name__ == "__main__":
    adverse_control()
    print("graph decoder words", graph_controls())
    for block in (1, 2, 3):
        print("block, base tables, split words", block, *lift_controls(block))
    for block in range(1, 9):
        for width in range(1, block + 1):
            if block % width == 0:
                layer_paths(block, width)
    print("one-block paths through b=8 passed")
