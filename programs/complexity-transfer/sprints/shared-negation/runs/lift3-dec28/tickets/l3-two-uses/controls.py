"""Finite checks for the two layers, bounded-read splice and piece labels.

These use tiny logical graphs with transmitting relays suppressed. There is
no search for a circuit or a placement. Run with assertions enabled.
"""
from itertools import combinations, product


def layers():
    # A decomposition of K4 into two different spanning paths.
    red = ((0, 1), (1, 2), (2, 3))
    blue = ((0, 2), (0, 3), (1, 3))
    edges = red + blue
    assert set(edges) == set(combinations(range(4), 2))
    # Each terminal option is represented by the set of incident links
    # where its bit is 1. The pair (vertex, link) is an incidence.
    ends = [(i, e) for e in edges for i in e]

    def test(rows, path):
        return any(
            all((e in chosen[i]) == (e in chosen[j]) for e in path for i, j in (e,))
            for chosen in product(*rows)
        )

    def singleton(values):
        return [(frozenset(e for j, e in values if i == j),) for i in range(4)]

    accepted = 0
    for bits in product(range(2), repeat=len(ends)):
        rows = singleton({pair for pair, bit in zip(ends, bits) if bit})
        a, b = test(rows, red), test(rows, blue)
        assert (a and b) == test(rows, edges)
        accepted += a and b
    assert accepted == 2 ** len(edges)
    for e in edges:
        rows = singleton({(e[0], e)})
        assert test(rows, red) == (e in blue)
        assert test(rows, blue) == (e in red)
    rows = singleton({(2, blue[0])})
    rows[0] += (frozenset((red[0], blue[0])),)
    assert test(rows, red) and test(rows, blue) and not test(rows, edges)
    slopes = {red[0], blue[0]}
    demands = [{len(s & slopes) % 2 for s in row} for row in rows]
    assert demands == [{0}, {0}, {1}, {0}]
    print("K4 singletons, accepted, indispensable links, doubled negative:",
          2 ** len(ends), accepted, len(edges), 1)


def good_blocks():
    # A nonempty set of size 1 or 2 chosen from five named pieces.
    choices = [s for s in range(1, 32) if s.bit_count() <= 2]
    good = 0
    for sets in product(choices, repeat=4):
        separated = all(not (a & b) for a, b in combinations(sets, 2))
        misses = all(sum(not (a & t) for a in sets) >= 2 for t in choices)
        assert separated == misses
        good += misses
    assert good == 360  # 5*4! singletons, or 4*10*3! with one repeated row
    print("assignments, good:", len(choices) ** 4, good)


def parity(menus, want):
    possible = {0}
    for menu in menus:
        possible = {a ^ b for a in possible for b in menu}
    return want in possible


def dual():
    options = (set(), {0}, {1}, {0, 1})
    count = accept = 0
    for length in range(1, 8):
        for rows in product(options, repeat=length):
            # Direct test of the complement, including empty rows.
            expected = not any(
                sum(bits) % 2 == 0
                for bits in product(*({0, 1} - row for row in rows))
            )
            both = any(len(row) == 2 for row in rows)
            odd = parity(({1 - b for b in row} for row in rows), 1)
            assert expected == (both or odd)
            count += 1
            accept += expected
    print("dual menus, accepted:", count, accept)


def splice():
    # Six independent information bits, with one four-block per bit.
    # Each pair of consecutive blocks forms a partition.
    blocks = tuple(map(frozenset, (
        (0, 1, 2, 3), (4, 5, 6, 7),
        (0, 2, 4, 6), (1, 3, 5, 7),
        (0, 1, 4, 5), (2, 3, 6, 7),
    )))
    rows = range(8)
    indices = range(6)
    neighbours = [frozenset(e for e in indices if i in blocks[e]) for i in rows]
    for e in range(0, 6, 2):
        assert not blocks[e] & blocks[e + 1]
        assert blocks[e] | blocks[e + 1] == set(rows)

    def outputs(x):
        return tuple(sum(x[e] for e in neighbours[i]) % 2 for i in rows)

    # A mask is a list of menus. Keep exactly the forced bits or a chosen
    # completion of a hole. All piece sets here are packed as small integers.
    def mix(a, b, sa, sb, use_a, fill):
        out = set()
        if sa & use_a:
            out.add(a)
        if sb & ~use_a:
            out.add(b)
        return out or {fill}

    tried = holes = doubled = multiple = max_extra = 0
    choices = [s for s in range(1, 256) if s.bit_count() <= 2]
    for x in product(range(2), repeat=6):
        a = outputs(x)
        for e in indices:
            # Same center with different single flips within one matching.
            z = tuple(x[f] ^ (e == f) for f in indices)
            y = tuple(z[f] ^ ((e ^ 1) == f) for f in indices)
            b = outputs(y)
            assert all(a[t] != b[t] for t in rows)
            order = sorted(blocks[e]) + sorted(blocks[e ^ 1])
            sx = [0] * 8
            for t, v in enumerate(order):
                sx[v] = (3 << (2 * (t % 4)))  # two occurrences each
            for i in blocks[e]:
                for use_x in choices:
                    sy = [choices[(13 * t + use_x) % len(choices)] for t in rows]
                    sy[i] = use_x
                    j = next(t for t in sorted(blocks[e]) if t != i and not sx[t] & use_x)
                    out = [mix(a[t], b[t], sx[t], sy[t], use_x, b[t] if t == j else a[t])
                           for t in rows]
                    assert out[i] == {a[i]} and out[j] == {b[j]}
                    holes += not (sx[i] & use_x) or not (sy[j] & ~use_x)
                    info = [mix(x[f], y[f], 255, 255, use_x, x[f]) for f in indices]
                    doubled += len(info[e]) == 2
                    active = neighbours[i] ^ neighbours[j]
                    assert e not in active and all(len(info[f]) == 1 for f in active)
                    assert (a[i] + b[j] + sum(x[f] for f in active)) % 2 == 1
                    assert not parity([out[i], out[j]] + [info[f] for f in active], 0)
                    multiple += len(neighbours[i] & neighbours[j]) > 1
                    extra = sum(len(menu) - 1 for menu in out + info)
                    assert extra <= 2 * (4 + 1)
                    max_extra = max(max_extra, extra)
                    tried += 1
    assert 0 < holes < tried and doubled == tried and multiple > 0
    print("hybrids, with hole at a selected row, common bit doubled,",
          "multiple cancellations, max surplus:", tried, holes, doubled, multiple, max_extra)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    layers()
    good_blocks()
    splice()
    dual()
