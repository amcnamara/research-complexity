"""Finite controls for the one-selector proof, independent of the host constants."""
from itertools import combinations, product


def bits(mask):
    return tuple(i for i in range(4) if mask >> i & 1)


def values(mask, axis):
    return {(i >> axis) & 1 for i in bits(mask)}


def dim(mask):
    return (0, 0, 1, 2, 2)[mask.bit_count()]


# Triangle incidence lists. Coordinates 0 and 1 refer to the outgoing
# and incoming edge, respectively. A pair with both ones connects them.
def components(raw):
    parts = [{j} for j in range(3)]
    for i, mask in enumerate(raw):
        if mask & 1 and mask & 8:
            ids = {i, (i - 1) % 3}
            merged = set().union(*(p for p in parts if p & ids))
            parts = [p for p in parts if not p & ids] + [merged]
    return parts


def marginal(raw, part):
    return [values(mask, axis) for i, mask in enumerate(raw) if not mask & 1
            for axis in range(2) if (i - axis) % 3 in part]


def dot(s, i, t):
    return ((s >> i & 1) * (t & 1)) ^ ((s >> ((i - 1) % 3) & 1) * (t >> 1))


def fails(raw, s):
    parities = [{dot(s, i, t) for t in bits(row)} for i, row in enumerate(raw)]
    return all(len(p) == 1 for p in parities) and sum(1 in p for p in parities) % 2


def slope_counts():
    neg = prod_neg = small = tight = pos = 0
    for raw in product(range(1, 16), repeat=3):
        space = [s for s in range(8) if all(not dot(s, i, t)
                 for i, row in enumerate(raw) if row & 1 for t in bits(row))]
        bad = [s for s in space if fails(raw, s)]
        coherent = any(all(row >> ((a >> i & 1) + 2 * (a >> ((i - 1) % 3) & 1)) & 1
                           for i, row in enumerate(raw)) for a in range(8))
        assert not (coherent and bad)
        pos += coherent
        if not bad:
            continue
        neg += 1
        width = sum(dim(row) for row in raw if not row & 1)
        assert len(bad) * 2 ** (width + 1) >= len(space)
        tight += len(bad) * 2 ** (width + 1) == len(space)
        if any(sum(len(values(row, i)) == 2 for i in range(2)) > 1
               for row in raw if not row & 1):
            continue
        prod_neg += 1
        parts = components(raw)
        masks = [sum(1 << i for i in part) for part in parts]
        assert all(s & mask in space for s in space for mask in masks)
        for s in bad:
            assert any(fails(raw, s & mask) for mask in masks)
        for part, mask in zip(parts, masks, strict=True):
            count = sum(fails(raw, s & mask) for s in space)
            h = sum(len(v) == 2 for v in marginal(raw, part))
            if count:
                small += 1
                assert count * 2 ** (h + 1) >= len(space)
    print("coherent, negative, product negative, failing pieces, tight density",
          pos, neg, prod_neg, small, tight)


def selector(x, mode):
    # Smaller constants than in the asymptotic construction.
    raw = tuple(x >> (i * 4) & 15 for i in range(3))
    seen = tuple(row if row & 1 else 0 for row in raw)
    b = sum(row.bit_count() for row in seen)
    omitted = [row for row in raw if not row & 1]
    z = len(omitted)
    active = z <= 2 and b >= 2
    high = active and b > 6
    p = sum(t.bit_count() for t in omitted)
    bad = any(all(len(values(row, j)) == 2 for j in range(2)) for row in omitted)
    lists = [marginal(raw, part) for part in components(raw)]
    h = [sum(len(v) == 2 for v in group) for group in lists]
    counts = [max(0, i - 1) for i in h]
    tag = max(sum(counts), (9 + p) * bad)
    if mode == "expose":
        tag = p
    if mode == "aggregate":
        e = sum(max(0, row.bit_count() - 1) for row in omitted)
        bonus = max(0, e - 1)
        f, upper = min(100, max(0, 16 * (b - 2) + bonus)), 100
    else:
        f, upper = 16 * (b - 2) + tag, 79
    if active and not high:
        assert 0 <= f <= upper
    elif mode != "aggregate":
        # Below the strip the candidate is unused. Above it use even
        # the worst clipped output from the last mismatched data slice.
        f = upper if high else 0
    r = sum(map(dim, raw)) // 2
    r0 = sum(map(dim, seen)) // 2
    assert 0 <= r - r0 <= 2 * z
    unit = 2 if mode == "even" else 1
    middle = r0 - r0 % unit + 8 + unit * f
    above = 9 + unit * upper
    s = max(r, active * middle, high * (r + above))
    assert (r >= s, active and middle >= s, high) == (
        not active, active and not high, high)
    if all(raw) and active and not high:
        g = (s - 8 - (r0 - r0 % unit)) // unit
        if mode == "aggregate":
            if bonus:
                assert g - 16 * (b - 2) + 1 + z == p
            else:
                assert sum(dim(t) for t in omitted) <= 1
        elif mode == "expose":
            assert g % 16 == p
        elif bad:
            assert g % 16 - 9 == p
        else:
            assert g % 16 == sum(counts)
            for i, group in enumerate(lists):
                if counts[i]:
                    exact = g % 16 - sum(q for j, q in enumerate(counts) if j != i) + 1
                    assert exact == h[i]
                    for j, received in enumerate(group):
                        other = sum(len(v) == 2 for a, v in enumerate(group) if a != j)
                        for val in (0, 1):
                            assert (val not in received) == (1 - val in received and other >= exact)
    return s, active and not high, seen


def deletions():
    comparisons = tests = middles = 0
    for mode in ("component", "aggregate", "even", "expose"):
        table = [selector(x, mode) for x in range(4096)]
        for x, (s, middle, seen) in enumerate(table):
            middles += middle
            for i in range(12):
                after = table[x & ~(1 << i)][0]
                assert after <= s
                comparisons += 1
                if middle:
                    zero = table[x & ~(1 << (i - i % 4))][0]
                    missing = not ((seen[i // 4] >> (i % 4)) & 1)
                    assert (max(zero, after) >= s) == missing
                    tests += 1
    print("selector comparisons, middle cases, visible bit tests", comparisons, middles, tests)


def flags(s, width, flip=None):
    active = {0}
    checks = []
    for j in reversed(range(width)):
        go = {prefix for prefix in active if s >= prefix + (1 << j)}
        checks.append(bool(go))
        left = not bool(go) if flip is None else not bool(s >> j & 1)
        if flip == j:
            left = not left
        active = ({p + (1 << j) for p in go} | (active if left else set()))
        if flip is not None and j == 1:
            return {p for p in active if s >= p + 1}
    return active, checks


def sensitivity():
    cuts = 0
    for width in range(2, 10):
        for s in range(1 << width):
            leaves, checks = flags(s, width)
            assert leaves == {s}
            assert checks == [bool(s >> j & 1) for j in reversed(range(width))]
            if s % 2:
                continue
            for j in range(1, width):
                if not (s >> j & 1):
                    continue
                # Force this earlier zero NOT output high. While the
                # remaining earlier bits are clamped, follow right children.
                lower = s - s % (2 << j) + (1 << j) - 2
                assert s >= lower + 1
                assert lower in flags(s, width, j)
                cuts += 1
    print("last NOT sensitivities", cuts)


def orientations():
    # At an edge in only the row flip set, the row blue-only endpoint
    # receives no conflicting row tuple, regardless of both column colors.
    cases = odd = 0
    edges = range(5)
    flips = [set(f) for f in combinations(edges, 2)]
    for row, col in product(flips, repeat=2):
        changed = row ^ col
        for turns in product((0, 1), repeat=len(changed)):
            pins = dict(zip(sorted(changed), turns, strict=True))
            # Colors 1,2,3 are red, blue, both. The opposing side may
            # even omit the pinned endpoint in the raw directed input.
            for i, end in pins.items():
                for opposite in (1, 2, 3):
                    red, blue = (2, opposite) if i in row else (opposite, 1)
                    offered = ({int(i in row)} if red & 1 else set()) | (
                        {int(i in col)} if blue & 2 else set())
                    assert offered <= {0}
                    assert end in (0, 1)
            contradiction = (len(row) ^ len(row - changed)) & 1
            assert contradiction == len(row - col) % 2
            odd += contradiction
            cases += 1
    print("directed pairs with turns, odd", cases, odd)


def bundles():
    # One selected matching on three edges. Coordinates of a word in
    # the dual are the common equation followed by the two endpoints
    # of each edge. Exhaust all subspaces by spans of ranks one to three.
    d = 3
    masks = range(1 << d)
    def canonical(w):
        return 1 | sum(1 << (2 * i + 1 + (1 - (w >> i & 1))) for i in range(d))

    def rejects(form, word):
        if not form & 1:  # The common pin is the only flipped right side.
            return False
        for i in range(d):
            pair = (form >> (2 * i + 1)) & 3
            # The information and the designated endpoint are both open.
            if pair.bit_count() != 1 or (pair >> (word >> i & 1) & 1):
                return False
        return True

    def span(gens):
        reached = {0}
        for g in gens:
            reached |= {x ^ g for x in reached}
        return frozenset(reached)

    reject = {form: {x for x in masks if rejects(form, x)} for form in range(128)}
    assert all(len(v) <= 1 for v in reject.values())
    assert all(reject[canonical(x)] == {x} for x in masks)
    tested = 0
    for r in range(1, 4):
        spaces = {span(gen) for gen in combinations(range(1, 128), r)}
        for space in spaces:
            if len(space) == (1 << r):
                covered = set().union(*(reject[f] for f in space))
                assert len(covered) <= 1 << (r - 1)
                tested += 1
    for r in range(1, d + 2):
        used = 0
        for prefix in range(1 << (d - r + 1)):
            family = {x for x in masks if x >> (r - 1) == prefix}
            space = span(canonical(x) for x in family)
            assert len(space) == 1 << r
            assert set().union(*(reject[f] for f in space)) == family
            used += 1
        assert used * (1 << (r - 1)) == 1 << d
    print("query spaces checked, optimal width levels", tested, d + 1)


def blocks():
    # Two pairs of parallel occurrences, with the two parity terminals
    # on each pair followed by a single global parity terminal.
    def part(a, b):
        return a, b, a ^ b, a ^ b

    parts = [part(a, b) for a, b in product(range(2), repeat=2)]
    words = [p + q + (p[2] ^ q[2],) for p, q in product(parts, repeat=2)]
    def permits(point, masks):
        return all(m & (1 << v) for v, m in zip(point, masks, strict=True))

    checks = 0
    for choices in product((1, 2, 3), repeat=9):
        l = {p[2] for p in parts if permits(p, choices[:4])}
        r = {q[2] for q in parts if permits(q, choices[4:8])}
        by_blocks = any(choices[-1] & (1 << (a ^ b)) for a, b in product(l, r))
        assert by_blocks == any(permits(word, choices) for word in words)
        checks += 1
    print("one deleted coordinate, mask products checked", checks)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    slope_counts()
    deletions()
    sensitivity()
    orientations()
    bundles()
    blocks()
