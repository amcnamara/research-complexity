"""Small truth tables and finite propagation checks. No ordinary-size assumption."""

from itertools import combinations, product

from packing import switches


def rail_checks():
    # All monotone maps of four signals P_1,P_2,N_1,N_2. Close projections
    # and constants under AND and OR. Bit positions are signal assignments.
    tables = {0, 65535} | {sum(1 << j for j in range(16) if j >> i & 1)
                           for i in range(4)}
    while True:
        extra = {v for a, b in combinations(tables, 2) for v in (a | b, a & b)}
        if extra <= tables:
            break
        tables |= extra
    assert len(tables) == 168
    diagonal = [x | ((3 ^ x) << 2) for x in range(4)]
    checked = hazards = supported = exact = eligible = 0
    for table in tables:
        f = [table >> j & 1 for j in diagonal]
        if any(f[x] > f[y] for x in range(4) for y in range(4) if x & y == x):
            continue
        eligible += 1
        for x, p, neg in product(range(4), repeat=3):
            if p & ~x or p | neg != 3:
                continue
            checked += 1
            fires = table >> (p | (neg << 2)) & 1
            witnesses = [y for y in range(4) if y & ~p == 0 and (y | neg) == 3 and f[y]]
            assert bool(witnesses) == bool(f[p])
            if witnesses:
                supported += 1
                assert f[x] and fires
            if not p & neg:
                exact += 1
                assert fires == f[p]
                assert not fires or f[x]
            if fires and not witnesses:
                hazards += 1
                assert p & neg
    assert hazards
    print("increasing diagonals", eligible, "checks", checked, "supported", supported,
          "exact", exact, "unsupported fires", hazards)


def bad_probe():
    # f = x1 AND x2. The second disjunct is identically zero on Boolean calls.
    for x1, x2 in product((False, True), repeat=2):
        guard = x1
        p1, p2, n1, n2 = False, x2, True, True
        lifted = (p1 and p2) or (p2 and n2)
        assert (guard and lifted) == (x1 and x2)
        if guard and not (x1 and x2):
            assert not (p1 and n1 or p2 and n2)
        if guard and lifted:
            assert p2 and n2 and not (p1 and p2)
    print("one unsupported low fire with exact enabled upper no")


def extraction():
    # The unique forced k-cliques supply ones, the removed edges supply zeros.
    _, cuts, witnesses = switches(1, 3, 2)
    families = 1 << len(cuts)
    forced = []
    for mask in range(families):
        selected = [i for i in range(len(cuts)) if mask >> i & 1]
        ones = set().union(*(witnesses[i] for i in selected))
        zeros = set().union(*(cuts[i] for i in selected))
        forced.append(len(ones & zeros))
    seen = repair = 0
    for owner in product(range(3), repeat=len(cuts)):
        # Give each pattern to the repair or one of two branches. Test the
        # smallest possible number of conflicts, separately in each branch.
        branches = [sum(1 << j for j, i in enumerate(owner) if i == h) for h in (1, 2)]
        max_conflicts = max(forced[mask] for mask in branches)
        assert 0 in owner or max_conflicts > 2
        if max_conflicts <= 2:
            repair += 1
        if max_conflicts <= 1:
            assert 0 in owner[:5]  # floor(2 * (1+1/2)^2) + 1 fixed patterns
        seen += 1
    print("assignments", seen, "forcing repair at cap two", repair)


def data():
    # Increasing parity extension. The odd/even states remember the existence
    # of a compatible word with that parity in the prefix.
    cases = shifts = 0
    for m in range(1, 8):
        for x in product((0, 1), repeat=m):
            even, odd = True, False
            for bit in x:
                z, o = 1-bit, bit
                even, odd = (even and z) or (odd and o), (even and o) or (odd and z)
            assert odd == sum(x) % 2
            cases += 1
        for fixed in range(1, 10):
            r = fixed + m
            p = r + 8
            for d in range(1, fixed+1):
                for u in range(r, p+1):
                    for v in range(u+d, p+1):
                        lo, hi = u-fixed+d, v-fixed
                        assert m <= lo <= hi <= hi+d <= p and hi-lo == v-u-d
                        for j in range(m+1):
                            assert lo-j == u-(fixed+j-d)
                            assert hi-j == v-(fixed+j)
                            assert hi+d-j == v-(fixed+j-d)
                            shifts += 1
    print("parity words", cases, "prefix changes", shifts)


if __name__ == "__main__":
    rail_checks()
    bad_probe()
    extraction()
    data()
