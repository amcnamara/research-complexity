"""Finite checks for the alternating and grouped bounds. Standard library only."""
from collections import Counter
from functools import cache
from itertools import product


@cache
def increasing(k):
    """Bit i of a table is its value at the input with mask i."""
    if k == 0:
        return (0, 1)
    prev = increasing(k - 1)
    return tuple(a | (b << (1 << (k - 1))) for a, b in product(prev, repeat=2)
                 if not a & ~b)


def at(table, x):
    return (table >> x) & 1


def groups():
    counts = Counter()
    for k in range(1, 6):
        universe = (1 << k) - 1
        args = range(universe + 1)
        excluded = {0, (1 << (1 << k)) - 1}
        for term in args:
            excluded.add(sum(1 << x for x in args if x & term == term))
            excluded.add(sum(1 << x for x in args if x & term))
        for g in increasing(k):
            counts["total"] += 1
            mins = [x for x in args if at(g, x) and all(
                not at(g, x ^ (1 << j)) for j in range(k) if x >> j & 1)]
            seen = set()
            for a in mins:
                if a.bit_count() < 2:
                    continue
                for b in mins:
                    for j in range(k):
                        bit = 1 << j
                        if not (a & ~b & bit):
                            continue
                        p, q, t = universe ^ a, a ^ bit, bit
                        if (p, q, t) in seen:
                            continue
                        seen.add((p, q, t))
                        for v in (0, 1):
                            assert at(g, q | (t * v)) == v
                            assert at(g, p * v | q) == v
                            assert at(g, q * v | t) == v
            assert bool(seen) == (g not in excluded)
            counts["applicable"] += bool(seen)
            counts["groupings"] += len(seen)
    print("outer", dict(counts))


ALT = sum(1 << i for i in range(8) if i & 1 or i & 6 == 6)
MAJ = sum(1 << i for i in range(8) if i.bit_count() >= 2)
M = 9
FULL = (1 << M) - 1
LEFT = 0b111 << 3
RIGHT = 0b11 << 6
EXTRA = 1 << 8


def circuits(mode):
    """On three core labels both short families are exactly the three pairs."""
    def test(s, side):
        if (s & 7).bit_count() >= 2:
            return True
        if mode == "split":
            mask = EXTRA | (LEFT if side == "L" else RIGHT)
            return s & mask == mask
        return side in mode and s.bit_count() > 2

    u = [test(s, "L") for s in range(FULL + 1)]
    v = [test(s, "R") for s in range(FULL + 1)]
    for bank in (u, v):
        short = [i for i in range(FULL + 1) if bank[i] and i.bit_count() <= 2]
        assert short == [3, 5, 6]
        assert all(not bank[i] or bank[i | (1 << j)]
                   for i in range(FULL + 1) for j in range(M))
    assert all(i & j for i in range(FULL + 1) if u[i] and i.bit_count() <= 2
               for j in range(FULL + 1) if v[j] and j.bit_count() <= 2)
    return u, v


def subsets(word):
    part = word
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & word


def cores(g):
    """All positive triples on three answer bits with no output equal to g."""
    for a, b, c in product(increasing(3), repeat=3):
        if g in (a, b, c) or (a & b | b & c | a & c) != g:
            continue
        yield [at(a, i) | at(b, i) << 1 | at(c, i) << 2 for i in range(8)]


def mixed(g):
    """Three independent words. Always drop an unused right label."""
    counts = Counter()
    tests = [circuits(mode) for mode in ("", "L", "LR")]
    left_ok = [any(s & i == i for i in (3, 5, 6)) for s in range(FULL + 1)]
    for core in cores(g):
        counts["cores"] += 1
        for f in increasing(3)[1:-1]:
            X = range(8)
            bit = [at(f, x) for x in X]
            one = [x for x in X if bit[x]]
            zero = [x for x in X if not bit[x]]

            def p(x, y, z):
                j = bit[x] | bit[y] << 1 | bit[z] << 2
                return core[j] | LEFT | (((x & y | z) & 1) << 8)

            for x, y, z in product(X, repeat=3):
                s = p(x, y, z)
                right = (FULL ^ s) & ~EXTRA  # Q at the complementary input
                ans = at(g, bit[x] | bit[y] << 1 | bit[z] << 2)
                assert not right & s
                assert left_ok[s] == ans and left_ok[right] != ans
                counts["raw"] += 1
                counts["strict"] += right != FULL ^ s
            for U, V in tests:
                for t in (one[:1] if g == ALT else one):
                    # For (3) put the second block at zero in the first test.
                    y0 = 0 if g == ALT else t
                    assert all(U[p(x, y0, 0)] for x in one)
                    failures = [x for x in zero if U[p(x, y0, 0)]]
                    if not failures:
                        counts["first"] += 1
                        continue
                    for w in failures:
                        r = p(w, y0, 0)
                        assert r.bit_count() >= 3
                        assert all(V[FULL ^ p(w, x, 7)] for x in zero)
                        missed = [y for y in one if V[FULL ^ p(w, y, 7)]]
                        if not missed:
                            counts["second"] += 1
                            continue
                        for y in missed:
                            # In the grouped case both tests must use this pair.
                            if g != ALT and y != t:
                                continue
                            top = p(w, y, 7)
                            assert (FULL ^ top).bit_count() >= 3
                            varying = top & ~r
                            assert not r & ~top and 1 <= varying.bit_count() <= 3
                            counts["width" + str(varying.bit_count())] += 1
                            terms = [v for v in subsets(varying) if left_ok[v | r]]
                            for z in X:
                                cur = p(w, y, z)
                                assert not r & ~cur and not cur & ~top
                                assert any(not v & ~cur for v in terms) == bit[z]
                                counts["outputs"] += 1
    print("alternating" if g == ALT else "majority", dict(counts))


def decision():
    """Test the case of (11) with actual positive tests on the grouped images."""
    U, V = circuits("split")
    counts = Counter()
    for n in range(1, 5):
        rows = range(1 << n)
        top = rows[-1]
        for f in increasing(n)[1:-1]:
            bit = [at(f, x) for x in rows]
            yes = [x for x in rows if bit[x]]
            no = [x for x in rows if not bit[x]]

            def p(x, y, z):
                return (bit[x] | bit[y] << 1 | bit[z] << 2 | LEFT |
                        (EXTRA if x & y else 0))

            def lower(u, x):
                return U[p(x, u, 0)]

            def upper(w, y):
                return not V[FULL ^ p(w, y, top)]

            assert all(lower(u, x) for u in yes for x in yes)
            assert all(not upper(w, x) for w in no for x in no)
            assert all(lower(u, w) == upper(w, u) == bool(w & u)
                       for w in no for u in yes)
            counts["examples"] += 1
            counts["neither_alone"] += (
                all(any(lower(u, w) for w in no) for u in yes) and
                all(any(not upper(w, u) for u in yes) for w in no))
            for prefer in (0, 1):
                wset, uset, steps = no, yes, []
                while wset and uset:
                    old = len(wset) * len(uset)
                    cols = [(0, u) for u in uset
                            if 2 * sum(lower(u, w) for w in wset) <= len(wset)]
                    lines = [(1, w) for w in wset
                             if 2 * sum(not upper(w, u) for u in uset) <= len(uset)]
                    options = (lines + cols) if prefer else (cols + lines)
                    kind, anchor = options[0]
                    steps.append((kind, anchor))
                    if kind:
                        uset = [x for x in uset if not upper(anchor, x)]
                    else:
                        wset = [x for x in wset if lower(anchor, x)]
                    assert 2 * len(wset) * len(uset) <= old
                assert len(steps) <= 2 * n + 1
                counts["max_steps"] = max(counts["max_steps"], len(steps))
                counts["both_used"] += len({i for i, _ in steps}) == 2
                for x in rows:
                    out = not wset
                    for kind, anchor in reversed(steps):
                        out = (upper(anchor, x) or out) if kind else (lower(anchor, x) and out)
                    assert out == bit[x]
                    counts["outputs"] += 1
    print("pair cover", dict(counts))


def tight():
    for d in range(3, 13):
        m = 1 << d
        a = (m - 1 - d) // 2
        b = m - 1 - d - a
        n = max(1, d - 3)
        ones = (1 << n) - 1
        pad = ((1 << (a + 1)) - 1) << 3

        def image(z):
            # x is false, y true, f is AND, so X=0 and Y=1.
            return pad | (3 if z == ones else 0) | ((z & ((1 << (d - 3)) - 1)) << (a + 4))

        words = {image(z) for z in range(ones + 1)}
        assert len(words) >= 2 ** (d - 3)
        assert image(0).bit_count() == a + 1
        assert m - image(ones).bit_count() == b + 1
        assert (image(ones) ^ image(0)).bit_count() == d - 1
        assert all(w.bit_length() <= m and not image(0) & ~w and not w & ~image(ones)
                   for w in words)
    print("width attained at d = 3 through 12")


if __name__ == "__main__":
    groups()
    mixed(ALT)
    mixed(MAJ)
    decision()
    tight()
