"""Finite adverse tests of the regional signs and common-parity splice."""
from itertools import combinations, product
from math import comb


def subsets(seq, k):
    return [frozenset(t) for t in combinations(seq, k)]


def regions():
    # Four-regular circulant on 12 rows, addresses indexed by edges.
    # Leaves 1 and 7, five transmission relays, private edges 01 and 78.
    rows = range(12)
    edges = {frozenset((i, (i + d) % 12)) for i in rows for d in (1, 2)}
    star = {i: frozenset(e for e in edges if i in e) for i in rows}
    assert len(edges) == 24 and all(len(s) == 4 for s in star.values())
    chain = [frozenset((i, i + 1)) for i in range(8)]
    private = frozenset((chain[0], chain[7]))
    support = frozenset(chain[1:7])
    guarded = {0, 1, 7, 8}
    tested = [b for j in range(1, 4) for b in subsets(rows, j)]
    single = (frozenset({0}), frozenset({1}), frozenset({0, 1}))
    zero = frozenset()
    local = units = negative = 0
    for left, right in product(single, repeat=2):
        menu = {i: {star[i] & private} for i in rows}
        menu[1] = {frozenset({chain[0], chain[1]}) if a else frozenset({chain[0]})
                   for a in left}
        menu[7] = {frozenset({chain[6], chain[7]}) if a else frozenset({chain[7]})
                   for a in right}
        for i in range(2, 7):
            menu[i] = {zero, star[i] & support}
        for i in (9, 10, 11):
            menu[i] = set().union(*(subsets(star[i], j) for j in range(5)))
        assert 48 <= sum(map(len, menu.values())) <= 144
        for b in tested:
            # Explicit locally consistent choice using a skipped relay.
            skip = min(set(range(2, 7)) - b)
            chosen = private | frozenset(chain[j] for j in range(1, 7)
                                         if (min(left) if j < skip else min(right)))
            assert all((star[i] & chosen) in menu[i] for i in b)
            local += 1
            for i in b:
                # A forced edge at the anchor cannot be homogeneous at its
                # other end, even if the region includes that other end.
                if i in guarded:
                    e, = star[i] & private
                    j, = e - {i}
                    assert all(e in a for a in menu[i])
                    assert all(e in a for a in menu[j])
                else:
                    assert zero in menu[i]
                units += 1
        if not left & right:
            # Charge at 0. Offsets are 1 on the prefix ending at the
            # endpoint with address 1 and slopes are 1 on the long link.
            end = 1 if 1 in left else 7
            offsets = frozenset(chain[:end])
            for i in rows:
                assert all((len(star[i] & offsets) + len(a & support)) % 2 == (i == 0)
                           for a in menu[i])
            negative += 1
        else:
            assignment = private | (support if min(left & right) else zero)
            assert all((star[i] & assignment) in menu[i] for i in rows)
    print("regional positives witnessed, unit statuses, odd masks:", local, units, negative)


def splice():
    # Two matchings on eight parity positions. A block index names a
    # separate information bit even when two incident bits agree in value.
    edges = [(i, (i + 1) % 8) for i in range(8)]
    matchings = (range(0, 8, 2), range(1, 8, 2))
    all_bits = range(8)
    sets = [frozenset(i for i in all_bits if (bits >> i) & 1) for bits in range(256)]

    def outputs(x):
        return tuple((i in x) ^ ((i - 1) % 8 in x) for i in all_bits)

    parities = {x: outputs(x) for x in sets}
    # Bits of these integers indicate piece membership. On changed
    # opposing blocks, include every piece or force a hole before filling.
    red = 0b01010101
    blue = 0b10101010
    all_pieces = red | blue
    count = odd = even = holes = maximum = 0
    for matching in matchings:
        for k in range(1, 5):
            for f, d in product(subsets(matching, k), repeat=2):
                if f == d:
                    continue
                changed = f ^ d
                gap = len(f - d)
                assert len(changed) == 2 * gap
                for z in sets:
                    x, y = z ^ f, z ^ d
                    hub = len(x) % 2
                    assert hub == len(y) % 2
                    for omit in (False, True):
                        count += 1
                        forced = [{parities[x][i]} for i in all_bits]
                        pins = []
                        for e in changed:
                            a, b = edges[e]
                            # First endpoint is red-only, second blue-only
                            # in the proof that selected this edge.
                            pin = b if e in f else a
                            pins.append(pin)
                            for i in (a, b):
                                own = red if i == a else blue
                                other = all_pieces
                                if omit and i == pin:
                                    other = red if e in f else blue
                                sx, sy = (own, other) if e in f else (other, own)
                                opts = set()
                                if sx & red:
                                    opts.add(parities[x][i])
                                if sy & blue:
                                    opts.add(parities[y][i])
                                if not opts:
                                    assert omit and i == pin
                                    holes += 1
                                forced[i] = opts or {parities[z][i]}
                            assert forced[pin] == {parities[z][pin]}
                        # Both donors use all information terminals on
                        # both sides. These menus have maximum surplus.
                        surplus = len(changed) + sum(len(row) - 1 for row in forced)
                        assert surplus == 4 * gap
                        maximum = max(surplus, maximum)
                        # Sum the chosen equations and the hub. Check all
                        # changed coefficients cancel, including overlaps.
                        surviving = set(all_bits)
                        for i in pins:
                            surviving ^= {i, (i - 1) % 8}
                        assert not surviving & changed
                        sign = (hub + sum(parities[z][i] for i in pins)
                                + len(x & surviving)) % 2
                        assert sign == gap % 2
                        if sign:
                            odd += 1
                        else:
                            even += 1
                            coherent = z ^ (f & d)
                            assert len(coherent) % 2 == hub
                            assert coherent ^ x <= changed
                            assert all(parities[coherent][i] in forced[i] for i in all_bits)
    assert count == odd + even and odd and even and holes
    print("splices, odd, even with coherent witness, filled holes, max surplus:",
          count, odd, even, holes, maximum)


def intersections():
    # Unions of disjoint pairs and an optional fixed point give the
    # half-degree exponent of the record test for k even and odd.
    families = comparisons = 0
    for m in range(2, 10):
        for t in range(1, min(m, 4) + 1):
            for extra in (0, 1):
                k = 2 * t + extra
                family = [frozenset(v for i in a for v in (2 * i, 2 * i + 1))
                          | (frozenset({2 * m}) if extra else frozenset())
                          for a in subsets(range(m), t)]
                families += 1
                assert len(family) == comb(m, t) <= (1 + 2 * m + extra) ** (k // 2)
                for f, d in product(family, repeat=2):
                    assert len(f - d) % 2 == 0
                    val = 1
                    for j in range(1, k // 2 + 1):
                        val *= len(f - d) - 2 * j
                    assert bool(val) == (f == d)
                    comparisons += 1
    print("intersection families, diagonal entries and off-diagonal tests:",
          families, comparisons)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    regions()
    splice()
    intersections()
