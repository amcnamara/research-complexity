"""Finite controls for the signed projection argument. No external packages."""
from functools import reduce
from itertools import combinations, permutations, product
from operator import xor


def parity(x):
    return x.bit_count() % 2


def support(bits):
    return [j for j in range(bits.bit_length()) if bits >> j & 1]


def constraints(points, coords, rhs):
    """All containing hyperplanes, unary ones first."""
    masks = [sum(1 << j for j in subset)
             for size in range(1, len(coords) + 1)
             for subset in combinations(coords, size)]
    for mask in masks:
        values = {parity(mask & p) for p in points}
        if len(values) == 1:
            yield mask | values.pop() << rhs


def project(parent, drop, keep, rhs, local, reduced):
    order = drop + keep + [rhs]
    pivots = dict.fromkeys(order, 0)
    for row in parent + sorted(local, key=lambda r: (r & ((1 << rhs)-1)).bit_count()):
        for j in order:
            if row >> j & 1:
                if not pivots[j]:
                    pivots[j] = row
                    break
                row ^= pivots[j]
    if reduced:
        for j in reversed(keep + [rhs]):
            if pivots[j]:
                for k in keep:
                    if k != j and pivots[k] >> j & 1:
                        pivots[k] ^= pivots[j]
    assert not pivots[rhs]
    return [pivots[j] for j in keep]


def cuts(edges, n):
    """Compute two matched subwords and actual projections on every proper cut."""
    rhs = 2 * len(edges)
    groups = range(n)
    inc = {u: [2*j + k for j, e in enumerate(edges)
               for k, v in enumerate(e) if v == u] for u in groups}
    eqs = [3 << (2*j) for j in range(len(edges))]
    # Addresses indexed by incidences, reused at both ends of every edge.
    assignments = [sum(eqs[j] for j in support(z)) for z in range(1 << len(edges))]
    masks = [sum(1 << j for j in inc[u]) for u in groups]
    charges = {z: sum(parity(m & z) << u for u, m in enumerate(masks))
               for z in assignments}
    seen = subwords = paths = 0
    for bits in range(1, (1 << n)-1):
        seen += 1
        active = support(bits)
        outside = [u for u in groups if u not in active]
        boundary = [j for u in active for j in inc[u]
                    if any(j ^ 1 in inc[v] for v in outside)]
        b = min(boundary)
        a = next(u for u in active if b in inc[u])
        d = next(u for u in outside if b ^ 1 in inc[u])
        z0 = next(z for z in assignments if charges[z] == 1 ^ (1 << a))
        z1 = next(z for z in assignments if (z ^ z0) >> b & 1 and
                  (charges[z] ^ 1) & ~bits == 0)
        pins = [b ^ 1]
        for u in outside:
            others = [j for j in inc[u] if j != b ^ 1]
            pins += others[:len(inc[u]) - 1 - (u == d)]
        assert len(pins) == sum(len(inc[u]) - 1 for u in outside)
        for loss in range(1, len(pins)+1):
            subwords += 1
            fixed = sum(1 << j for j in pins[:loss])
            def equations(z):
                local = {}
                for u in outside:
                    points = {p & masks[u] for p in assignments
                              if parity(p & masks[u]) == (u == 0)
                              and not (p ^ z) & fixed & masks[u]}
                    assert len(points) == 1 << (len(inc[u]) - 1 -
                                                  (fixed & masks[u]).bit_count())
                    local[u] = list(constraints(points, inc[u], rhs))
                return local
            pair = [equations(z) for z in (z0, z1)]
            # Test one drop and every order of singleton drops.
            schedules = [[outside]] + [[[u] for u in order]
                                        for order in permutations(outside) if len(order) > 1]
            for stages, reduced in product(schedules, (False, True)):
                paths += 1
                rows = []
                for table in pair:
                    data = list(eqs)
                    live = list(range(rhs))
                    for part in stages:
                        drop = sorted(j for u in part for j in inc[u])
                        live = [j for j in live if j not in drop]
                        local = [r for u in part for r in table[u]]
                        data = project(data, drop, live, rhs, local, reduced)
                    rows.append(data)
                k = live.index(b)
                for mat, z in zip(rows, (z0, z1)):
                    assert mat[k] == (1 << b) | ((z >> b & 1) << rhs)
                    assert sum(row >> b & 1 for row in mat) == 1
                assert rows[0][k] ^ rows[1][k] == 1 << rhs
                witness = z0 ^ (1 << b)
                mixed = rows[0].copy()
                mixed[k] = rows[1][k]
                assert all(parity(masks[u] & witness) == (u == 0) for u in active)
                assert all(not parity(r & (witness | 1 << rhs)) for r in mixed)
                if reduced:
                    assert all(not ((r ^ s) & ((1 << rhs)-1)) for r, s in zip(*rows))
    return seen, subwords, paths


# A signed bit is the subset of values carried by its wires.
# 0 = neither, 1 = false, 2 = true, 3 = both. Keep the two signs separately
# even at a missing input (in particular, no "choose one sign" shortcut).
def exact(v):
    return 1 << v


def inv(x):
    return ((x & 1) << 1) | (x >> 1)


def both(x, y):
    return ((x | y) & 1) | (x & y & 2)


def either(x, y):
    return ((x & y) & 1) | ((x | y) & 2)


def unequal(x, y):
    return either(both(x, inv(y)), both(inv(x), y))


def dual_insert(rows, size):
    slots = [[1] * size for _ in range(size)]
    for x in rows:
        for k, b in enumerate(slots):
            u, v = both(x[k], inv(b[k])), both(x[k], b[k])
            slots[k] = [either(z, both(u, t)) for t, z in zip(x, b)]
            x = [both(inv(u), unequal(t, both(v, z))) for t, z in zip(x, b)]
    return slots


def triangle(charge, h):
    """Exterior vertices 0,1, active vertex 2. One drop, exterior rank 2."""
    # Pairs at coordinates (0,1), (2,3), (4,5). Edge equalities below.
    rank = 2
    live = rank >= h
    rows = [[exact(row >> j & 1) if live else 0 for j in range(7)]
            for row in (0b10001, 0b00110, 0b101000)]
    flags = []
    for width in (1, 2):
        for i, q in enumerate(charge[:2]):
            values = [a for a in range(4) if parity(a) == q]
            for mask in range(1, 4):
                if mask.bit_count() != width:
                    continue
                for value in (0, 1):
                    hits = [a for a in values if parity(a & mask) == value]
                    sign = 0
                    for j in range(rank + 1):
                        if h <= j <= rank:  # root guard and bin threshold
                            deny = len(hits) < len(values)
                            allow = bool(hits) and 1 + (len(hits)-1) >= j
                            sign |= int(deny) | (int(allow) << 1)
                    if i == 0 and mask == 1 and value == 0:
                        flags.append(sign)
                    if i == 0 and mask == 3 and value == 1:
                        flags.append(sign)
                    row = (mask << (2*i)) | (value << 6)
                    rows.append([sign if row >> k & 1 else 1 for k in range(7)])
    tail = [row[4:] for row in dual_insert(rows, 7)[4:]]
    accept = False
    for value in range(4):
        if parity(value) == charge[2]:
            test = support(value | 4)
            if all(reduce(unequal, [row[j] for j in test], 1) & 1 for row in tail):
                accept = True
    return flags, tail, int(accept)


def parity_filter():
    # Exhaust the four-bit port words on a degree-two triangle.
    full = range(4)
    local = [[t for t in full if w >> t & 1] for w in range(16)]
    addr = [(a + 2*b, b + 2*c, a + 2*c) for a, b, c in product(range(2), repeat=3)]
    good = rejects = edge_only = 0
    for lists in product(local, repeat=3):
        flags = [{parity(t) for t in row} for row in lists]
        sat = any(all(t in row for t, row in zip(z, lists)) for z in addr)
        passes = any(reduce(xor, p) == 0 for p in product(*flags))
        # A last coordinate giving active parity can use this necessary
        # condition. Exact exterior assignments obey it for every active word.
        exterior = {i ^ j for i in flags[0] for j in flags[1]}
        possible = {parity(z[2]) for z in addr if z[0] in lists[0] and z[1] in lists[1]}
        assert possible <= exterior
        assert passes == bool(exterior & flags[2])
        assert passes or not sat
        good += sat
        if all(len(s) == 1 for s in flags) and not passes:
            rejects += 1
            edge_only += all(any(z[i] in lists[i] and z[j] in lists[j] for z in addr)
                             for i, j in combinations(range(3), 2))
    return good, rejects, edge_only


def main():
    print("proper cuts / cut-loss pairs / elimination trials")
    print("cycle", cuts([(0, 1), (1, 2), (2, 3), (3, 0)], 4))
    print("K5", cuts(list(combinations(range(5), 2)), 5))
    for q in (0, 1):
        print("triangle", "positive" if not q else "negative")
        for h in (3, 2, 1, 0):
            flags, data, answer = triangle((q, 0, 0), h)
            print(h, flags, data, answer)
            assert answer == int(h < 2 or (h == 2 and q == 0))
            assert flags[0] == (0 if h > 2 else 1 if h == 2 else 3)
            assert flags[1] == (0 if h > 2 else exact(q))
    print("triangle coherent / fixed odd rejects / passing all edge tests", parity_filter())


if __name__ == "__main__":
    main()
