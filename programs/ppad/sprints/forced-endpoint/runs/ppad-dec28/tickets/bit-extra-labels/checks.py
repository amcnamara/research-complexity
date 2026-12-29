"""Synthetic label tests for padding.md, copies.md and rank.md. No inputs."""
from collections import defaultdict
from itertools import combinations


def bit(x, i):
    return (x >> i) & 1


def pack(bits):
    return sum(v << i for i, v in enumerate(bits))


def fixture(n):
    # Labels start at zero. Colour is the low bit of a vertex, outside data.
    edges = [(i, (i + k) % n) for k in (0, 1) for i in range(n)]
    edges.extend((i, (i + 2) % n) for i in range((n + 1) // 2))
    pi = [next(k for k, (u, _) in enumerate(edges) if u == i) for i in range(n)]
    rho = [next(k for k, (u, v) in enumerate(edges) if u and v == j) for j in range(n)]

    def layer(side, z):
        return pack((e[0] == 0) ^ bit(z, e[side]) for e in edges)

    def s(x):
        return 2 * pack((i == 0) ^ bit(x, 1 + pi[j]) for i, j in edges)

    def p(x):
        return 2 * pack(bit(x, 1 + rho[i]) for i, _ in edges)

    u, v = ([layer(side, z) for z in range(1 << n)] for side in range(2))
    answers = (set(u) ^ set(v)) - {0}
    assert len(set(u) & set(v)) == 2 and len(answers) == (2 << n) - 5
    return len(edges), s, p, u, v, answers


def width_rows(words, mask):
    rows = defaultdict(set)
    for x in words:
        rows[x & mask].add(x & ~mask)
    return {p: frozenset(r) for p, r in rows.items()}


def width(rows, mask):
    return len(set(rows.values())) + (len(rows) < 1 << mask.bit_count())


def binary_rank(rows):
    # Index columns with the suffix itself, using symmetric differences.
    basis = {}
    for row in rows.values():
        while row:
            pivot = max(row)
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis)


def optimize(cuts):
    best = []
    for mask, w in enumerate(cuts):
        prev = [best[mask ^ (1 << j)] for j in range(mask.bit_length()) if bit(mask, j)]
        best.append(max(w, min(prev, default=0)))
    return best[-1]


def copies_at_cut(orig, expanded, origin, mask):
    # cut on the schedule induces a prefix by first occurrence
    seen = pending = 0
    for j, source in enumerate(origin):
        if bit(mask, j):
            seen |= 1 << source
        else:
            pending |= 1 << source
    pending &= seen
    old = width_rows(orig, seen)
    new = width_rows(expanded, mask)
    pairs = {(row, prefix & pending) for prefix, row in old.items()}
    assert len(old) == len(new)  # same number of live prefixes
    assert len(set(new.values())) == len(pairs)
    assert width(old, seen) <= width(new, mask) <= (width(old, seen) << pending.bit_count()) + 1
    return width(new, mask)


def test_copies(orig, m, h):
    aliases = list(range(m)) + [1] * h
    expanded = {pack(bit(x, j) for j in aliases) for x in orig}
    old = optimize([width(width_rows(orig, mask), mask) for mask in range(1 << m)])
    new = optimize([copies_at_cut(orig, expanded, aliases, mask)
                    for mask in range(1 << len(aliases))])
    assert new >= old
    print("optimal width, original and duplicated", old, new)

    # Copies of the same bit straddle many cuts, with other data between runs.
    long_order = [1] + [1 if j % 64 else j // 64 + 2 for j in range(1, 447)] + [0, 2, 1]
    assert set(long_order) == set(range(m))
    long_words = {pack(bit(x, j) for j in long_order) for x in orig}
    cuts = [copies_at_cut(orig, long_words, long_order, (1 << k) - 1)
            for k in range(1 + len(long_order))]
    print("long order, positions, copies of bit 1, width", len(long_order),
          long_order.count(1), max(cuts))

    # All words accepted before duplication, with many different pending bits.
    full = set(range(256))
    for schedule, expected in ((list(range(8)) * 2, 256),
                               ([j // 2 for j in range(16)], 3)):
        out = {pack(bit(x, i) for i in schedule) for x in full}
        assert max(copies_at_cut(full, out, schedule, (1 << k) - 1)
                   for k in range(17)) == expected


def essential(table, d):
    names = [0] * d
    for i in range(d):
        changes = 0
        for x, y in enumerate(table):
            changes |= y ^ table[x ^ (1 << i)]
        for j in range(d):
            names[j] |= bit(changes, j) << i
    return names


def maps(m, h):
    data = (1 << m) - 1
    helpers = (1 << h) - 1

    def update(x, kind):
        u, z = x & data, x >> m
        diff = ((z << 1) & helpers) if kind == "differences" else 0
        y = z ^ diff ^ (helpers * bit(u, 1))
        if kind == "nonlinear":
            # One marked helper fans out into many rows. Bit 2 stays fixed.
            targets = data & ~7
            u ^= ((y & 1) << 1) ^ ((y & 1) * bit(u, 2) * targets)
        return u | (y << m)

    for kind in ("independent", "differences", "nonlinear"):
        forward = [update(x, kind) for x in range(1 << (m + h))]
        assert forward[0] == 0 and len(set(forward)) == len(forward)
        inv = [None] * len(forward)
        for x, y in enumerate(forward):
            assert bit(x, 0) == bit(y, 0)
            inv[y] = x
        yield kind, forward, inv


def test_maps(M, s, p, orig, h):
    m, d = M + 1, M + 1 + h
    data = (1 << m) - 1
    for kind, enc, inv in maps(m, h):
        a = max(r.bit_count() for r in essential(enc, d))
        reads = essential(inv, d)
        b = max(r.bit_count() for r in reads)
        marks = 0
        for row in reads[1:m]:
            marks |= row
        if kind == "independent":
            assert a == b == 2
        elif kind == "differences":
            for i in range(1, h + 1):
                assert reads[m + i - 1] == (((1 << i) - 1) << m) | (2 * (i % 2))
            assert a == 3 and b == h + (h % 2)
        else:
            assert (a, b) == (4, 3) and marks == (data ^ 1) | (1 << m)
        f, g = ([enc[func(z & data)] for z in inv] for func in (s, p))
        cap = max(r.bit_count() for table in (f, g) for r in essential(table, d))
        assert cap <= a * b
        assert g[0] == 0 and f[0] != 0 and g[f[0]] == 0
        outs = {x for x in range(1 << d) if g[f[x]] == x}
        ins = {x for x in range(1 << d) if f[g[x]] == x}
        assert outs == {enc[x] for x in range(1 << m) if p(s(x)) == x}
        assert ins == {enc[x] for x in range(1 << m) if s(p(x)) == x}
        allowed = {enc[x] for x in orig}
        assert (outs ^ ins) - {0} == allowed
        if kind == "independent":
            reference = f, g
        elif kind == "differences":
            assert (f, g) == reference and cap == 1
        # Decoding an answer can succeed even with an invalid suffix.
        assert any((z & data) in orig and y not in allowed for y, z in enumerate(inv))
        projected = {y & marks for y in allowed}
        assert len(projected) == len(allowed)
        rank = {mask: binary_rank(width_rows(projected, mask))
                for mask in range(1 << d) if not (mask & ~marks)}
        for mask in range(1 << d):
            assert binary_rank(width_rows(allowed, mask)) >= rank[mask & marks]
        print(kind, "forward, inverse, rewritten, marks", a, b, cap, marks.bit_count())


def test_image_only(M, u, v, ans):
    # Data edges 0=(0,0), 3=(0,1), 5=(2,0) in the three-per-shore example.
    # Edge 1 is different from these. Forget its bit on a joint violation.
    def code(x):
        bad_row = bit(x, 0) ^ bit(x, 3)
        bad_col = bit(x, 0) ^ bit(x, 5) ^ 1
        data = x & ~2 if bad_row and bad_col else x
        return data | (bit(x, 0) << M)

    def decode(y):
        return y & ((1 << M) - 1)

    assert len({code(x) for x in range(1 << M)}) < 1 << M
    assert all(decode(code(x)) == x for x in u + v)
    assert any(decode(code(x)) != x for x in range(1 << M))
    allowed = {code(x) for x in ans}
    for y in range(2 << M):
        assert (y in allowed) == (decode(y) in ans and code(decode(y)) == y)
    assert any((code(x) ^ (1 << M)) not in allowed for x in ans)

    # Test a splice of two layer encodings invalid only by re-encoding.
    a, b = next((x, y) for x in u if x in ans for y in u if bit(x, 0) != bit(y, 0))
    mixture = decode(code(a)) | (code(b) & (1 << M))
    assert decode(mixture) == a and code(a) != mixture and mixture not in allowed

    # Colour is a spectator. Exhaust the Cartesian product of the two registers.
    for x in range(1 << M):
        for z in range(2 << M):
            y = z ^ code(x)
            t = x ^ decode(y)
            recovered = t ^ decode(y)
            assert (recovered, y ^ code(recovered)) == (x, z)
            assert (z == 0 and x in ans) == (t == 0 and y in allowed)
    print("image-only completion, register pairs", 1 << (2 * M + 1))


def test_flags(m, s, p, orig):
    cube = range(1 << m)
    mask = (1 << m) - 1
    u0, v0 = p(s(0)), s(p(0))

    def flags(x):
        return (p(s(x)) ^ x ^ u0) | ((s(p(x)) ^ x ^ v0) << m)

    def scan(x, y):
        return x != 0 and ((y & mask == u0) != (y >> m == v0))

    exact = {(x, flags(x)) for x in orig}
    assert flags(0) == 0
    assert max(v.bit_count() for v in essential([flags(x) & mask for x in cube], m)) <= 2
    assert max(v.bit_count() for v in essential([flags(x) >> m for x in cube], m)) <= 2
    for x in cube:
        y = flags(x)
        assert scan(x, y) == (x in orig)
        for j in range(2 * m):
            assert (x, y ^ (1 << j)) not in exact
    common = s(0)
    assert common and p(s(common)) == s(p(common)) == common
    wrong = flags(common) ^ (1 << m)
    assert scan(common, wrong) and (common, wrong) not in exact
    print("consistent flag checks, total false positives", len(cube), 2 * mask**2 - len(exact))


def test_forgetting():
    # The duplicate of the three-bit address comes first and is unique.
    q = 3
    t = 1 << q
    old = {x | (i << t) for x in range(1 << t) for i in range(t) if bit(x, i)}
    extended = {(w << q) | (w >> t) for w in old}
    assert len(extended) == len(old)
    assert {w >> q for w in extended} == old
    before = max(width(width_rows(extended, (1 << k) - 1), (1 << k) - 1)
                 for k in range(2 * q + t + 1))
    mask = (1 << t) - 1
    after = width(width_rows(old, mask), mask)
    assert before == t + 1 and after == 1 << t
    print("duplicate address order and data-first cut after deletion", before, after)


def test_patterns():
    _, _, _, u, v, ans = fixture(6)
    for layer in (u, v):
        for slots in combinations(range(6), 3):
            patterns = {tuple(bit(z, i) for i in slots)
                        for z, x in enumerate(layer) if x in ans}
            assert len(patterns) == 8
    print("all 40 three-label projections covered")


def main():
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    M, s, p, u, v, ans = fixture(3)
    assert M == 8
    orig = {2 * x for x in ans}
    test_copies(orig, M + 1, 5)
    test_maps(M, s, p, orig, 5)
    test_image_only(M, u, v, ans)
    test_patterns()
    test_forgetting()
    test_flags(M + 1, s, p, orig)


if __name__ == "__main__":
    main()
