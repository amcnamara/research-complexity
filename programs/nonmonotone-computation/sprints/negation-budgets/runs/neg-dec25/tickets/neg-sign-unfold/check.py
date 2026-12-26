"""Finite checks of the cut, the two revised branches and the address tests."""
from functools import cache
from itertools import product


def below(a, b):
    return all(x <= y for x, y in zip(a, b))


@cache
def tables(n):
    if not n:
        return ((0,), (1,))
    old = tables(n-1)
    return tuple(a+b for a, b in product(old, repeat=2) if below(a, b))


def increasing(f):
    m = len(f).bit_length()-1
    return all(f[x] <= f[x | (1 << i)] for x in range(len(f)) for i in range(m))


def control():
    for target in (0, 2):
        original, naive, corrected = [], [], []

        def branch(x, upper):
            guard = (x & 3) == 3 and bool(x & 12)
            bit = (x >> target) & 1
            return (guard and bit) if upper else (guard or bit)

        for word in range(32):
            x, port = word & 15, word >> 4
            lifted = bool(port and x & 12)
            raw_a, raw_b = branch(x, True), branch(x, False)
            original.append((x >> target) & 1)
            naive.append(branch(x, lifted))
            low = branch(x if port else x & ~3, False)
            high = branch(x | 3 if port else x, True)
            corrected.append(raw_a or (raw_b and (high or (low and not lifted))))
        assert increasing(corrected)
        for x in range(16):
            pos = x | (16 if x & 3 == 3 else 0)
            assert naive[pos] == original[x]
            if target == 2:
                assert corrected[pos] == original[x]
        if target == 2:
            assert naive[4] and not naive[20]
        else:
            assert original[5] and not corrected[5]
    print("four-bit control and both adverse tests passed")


def map_lists(gates):
    """All pairs of minimal clearing sets and all pairs of minimal insertions."""
    full = 7
    masks = []
    for h in gates:
        options = []
        for insert in (False, True):
            valid = {w for w in range(8)
                     if (h[w] if insert else not h[full ^ w])}
            options.append([w for w in valid if all(w == v or w & v != v for v in valid)])
        masks.append(options)

    def make(insert):
        maps = []
        for choice in product(*(options[insert] for options in masks)):
            row = []
            for z in range(32):
                x, y = z & 7, z >> 3
                for i, bits in enumerate(choice):
                    if (y >> i) & 1:
                        if insert:
                            x |= bits
                    elif not insert:
                        x &= ~bits
                row.append(x)
            maps.append(row)
        return maps

    return make(False), make(True)


def check_overlap():
    kept = failed = checked = 0
    words = range(8)
    for flag in range(2):
        gates = [tuple((x & mask == mask) if flag else bool(x & mask) for x in words)
                 for mask in (3, 6)]
        encode = [x | (gates[0][x] << 3) | (gates[1][x] << 4) for x in words]
        rs, ss = map_lists(gates)
        for top in tables(2):
            if top[0] or not top[-1]:
                continue
            # Include a direct occurrence of raw bit zero.
            W = [top[z >> 3] or (z & 1 and z & 4 != 0) for z in range(32)]
            G = tuple(W[encode[x]] for x in words)
            for z in range(32):
                assert all(G[r[z]] <= W[z] for r in rs)
                assert all(W[z] <= G[s[z]] for s in ss)
                assert all(r[z] & s[z] == r[z] for r, s in product(rs, ss))
            for a, b in product(tables(3), repeat=2):
                if not below(a, b):
                    continue
                f = tuple(a[x] if G[x] else b[x] for x in words)
                if not increasing(f):
                    continue
                for downs, ups in [([r], [s]) for r, s in product(rs, ss)] + [(rs, ss)]:
                    L = [any(b[r[z]] for r in downs) for z in range(32)]
                    U = [all(a[s[z]] for s in ups) for z in range(32)]
                    mid = [U[z] or (L[z] and not W[z]) for z in range(32)]
                    out = [a[z & 7] or (b[z & 7] and mid[z]) for z in range(32)]
                    assert increasing(mid) and increasing(out)
                    tests = all((not U[encode[x]]) if G[x] else (U[encode[x]] or L[encode[x]])
                                for x in words if b[x] and not a[x])
                    recovered = tuple(out[z] for z in encode) == f
                    assert recovered == tests
                    kept += int(recovered)
                    failed += int(not recovered)
                    checked += 32
    assert kept and failed
    print("overlap", kept, "recovered", failed, "failed recovery", checked, "words")


def connectivity_control():
    edges = [(i, j) for j in range(4) for i in range(j)]

    def h(v):
        reached = {0}
        for _ in range(3):
            for i, (a, b) in enumerate(edges):
                if v & (1 << i) and (a in reached or b in reached):
                    reached.update([a, b])
        return 3 in reached

    def values(x):
        v, u, selector = x & 63, (x >> 6) & 7, (x >> 9) & 1
        c, bit, dummy = (u >> 0) & 1, (u >> 1) & 1, (u >> 2) & 1
        a0, b0 = c & bit, bit | (c & dummy)
        a = h(v) & (selector | a0)
        b = selector | (h(v) & (b0 | (c & (v & 1))))
        return a, b, h(v) & c, selector | (h(v) & bit)

    out = []
    for z in range(2048):
        x, y = z & 1023, z >> 10
        a, b, g, f = values(x)
        assert a <= b and (a if g else b) == f
        r, s = (x if y else x & ~63), (x | 63 if y else x)
        W = y & (x >> 6)
        assert values(r)[2] <= W <= values(s)[2]
        result = a or (b and (values(s)[0] or (values(r)[1] and not W)))
        if y == h(x & 63):
            assert result == f
        out.append(result)
    assert increasing(out)
    print("connectivity control", len(out), "words")


def addresses():
    """All pairs of address types, all comparable queries, one four-bit cell."""
    pairs = [(1 << a, 15 ^ (1 << b)) for a, b in product(range(4), repeat=2) if a != b]
    ordered = [(u, v) for u, v in product(range(64), repeat=2) if u & v == u]
    count = drops0 = drops1 = 0
    for anchors in product(pairs, repeat=2):
        rows = []
        for signs in range(4):
            table = []
            for word in range(64):
                w, address = word & 15, word >> 4
                g = w.bit_count() >= 2
                ans = False
                for i, (x, y) in enumerate(anchors):
                    plus = g or x & w == x
                    minus = g and w & y != w
                    if address & (1 << i):
                        ans |= plus if signs & (1 << i) else minus
                table.append((g and ans, g or ans))
            for i, (x, y) in enumerate(anchors):
                value = bool(signs & (1 << i))
                word = (x if value else y) | (16 << i)
                assert table[word][int(value)] == value
            rows.append(table)
        for i, j in product(range(4), repeat=2):
            forward = [anchors[t] for t in range(2) if (i & ~j) & (1 << t)]
            for u, v in ordered:
                count += 1
                lo, hi = rows[i][u], rows[j][v]
                if lo[0] and not hi[0]:
                    drops0 += 1
                    assert (u & 15).bit_count() >= 2
                    assert any(u & 15 & y == u & 15 for _, y in forward)
                if lo[1] and not hi[1]:
                    drops1 += 1
                    assert (v & 15).bit_count() < 2
                    assert any(v & x == x for x, _ in forward)
    assert drops0 and drops1
    print("address comparisons", count, "A drops", drops0, "B drops", drops1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    control()
    check_overlap()
    connectivity_control()
    addresses()
