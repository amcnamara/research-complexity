"""Compare the old one-round promise separator to two rounds of filtering."""
from collections import Counter
from math import comb

from graphs import Modified, add, induced, mask, members, qualified_edges, remove


def two(g, full, stats):
    # The s joined vertices are twins. While present, they have
    # maximum degree and see every high vertex in their closed row.
    rows, s, d = g.rows, g.s, g.d
    live = (1 << g.A)-1
    C = mask(g.C)
    stationary = mask(g.stationary)
    for i, (threshold, closed) in enumerate([(116*d-1, 64*d), (g.H-1, g.H)]):
        assert live.bit_count() >= max(threshold+1, closed)
        high = mask(x for x in members(live)
                    if (rows[x] & live).bit_count() >= threshold)
        if high.bit_count() < closed:
            assert not full and i == 1
            stats["empty final graph"] += 1
            return 0
        keep = mask(x for x in members(live)
                    if (rows[x] & live).bit_count() >= g.H-1
                    and ((rows[x] | (1 << x)) & high).bit_count() >= closed)
        if full:
            if i == 0:
                assert high == (C ^ mask(range(2*d))) | stationary
                fixed = C | stationary | mask(g.P) | mask(g.Q)
                assert (fixed & keep) == fixed
                assert keep & ~fixed & ~mask(g.spaces[3]) == 0
                stats["surviving bank supports"] += (keep & ~fixed).bit_count()
            else:
                assert high == C | stationary and keep == C
        live = keep
    assert live & ~C == 0
    return comb(s, 2)+s*live.bit_count()+induced(rows, live)


def check(g, stats, compare):
    threshold = comb(g.s+g.H, 2)
    assert two(g, True, stats) == threshold
    stats["intact"] += 1
    for i, edge in enumerate([(g.main[0][-1], g.main[1][0]),
                              (g.main[0][0], g.rem[3][0]),
                              (g.rem[0][0], g.rem[1][0])]):
        remove(g.rows, *edge)
        assert two(g, False, stats) < threshold
        if compare and i == 0:
            assert qualified_edges(g) >= threshold
            stats["old false positives"] += 1
        add(g.rows, *edge)
        stats["deletions"] += 1


if __name__ == "__main__":
    stats = Counter()
    for d, odd, b, T in [(24, 0, 1, 1), (48, 1, 1, 3), (48, 0, 3, 1)]:
        g = Modified(2048*d+odd, b, T, 42)
        check(g, stats, True)
        while g.r <= g.r1:
            for j in range(T):
                g.step([g.central(i)[-b:] for i in range(3)])
                check(g, stats, d == 24)
            g.complete()
            check(g, stats, d == 24)
        assert g.s+g.H-1 < g.s+116*d-1
        assert comb(g.s+g.H, 2) < comb(g.v, 2)
        stats["isolated clique failures"] += 1
    print(dict(stats))
