"""All raw inputs and physical proof matrices for the two-edge control."""
from itertools import product

# Coordinates on this path are the two incident edge reports, in edge order.
# Block 3 selects the control value.
sizes = (2, 4, 2, 2)
offsets = (0, 2, 6, 8)
words = list(product(*(range(d) for d in sizes)))
pairs = [(v, w, t) for v, w, t in product(words, words, range(2))]
full = 1 << sum(sizes)


def support(v):
    return sum(1 << (o + d) for o, d in zip(offsets, v))


def contains(x, y):
    return x & y == y


def data(x):
    a, b, c, u = [
        [d for d in range(size) if (x >> (o + d)) & 1]
        for o, size in zip(offsets, sizes)
    ]
    left = set(a + [d // 2 for d in b])
    right = set(c + [d % 2 for d in b])
    occupied = all((a, b, c, u))
    q = len(left) == 2 or len(right) == 2
    high = q or 1 in u
    guard = high or all(0 in s for s in (a, b, c))
    answer = occupied and (high or not guard)
    assert answer == (occupied and (1 in u or 1 in left or 1 in right))
    return occupied, occupied and high, guard, answer


def orientation(w, u):
    return (w // 2, w, w % 2, u)


def language(h, v, w, t):
    if v != w or v[1] != 2 * v[0] + v[2]:
        return True
    if v[3] == 1:
        return h[v[1]]
    return v[1] != 0 and t == h[v[1]]


def enabled(supports):
    a = bytearray(full)
    for s in supports:
        a[s] = 1
    for i in range(sum(sizes)):
        bit = 1 << i
        for x in range(full):
            if x & bit:
                a[x] |= a[x ^ bit]
    return a


def matrices(lang):
    # Balanced conjunction of the four blocks. The 4-way OR is binary.
    # Each (block indices, allowed row assignments) describes a physical
    # occurrence type, including proper OR subtrees and the raw leaves.
    shapes = []
    for i, n in enumerate(sizes):
        for width in (1, 2, 4):
            for start in range(0, n, width):
                if width <= n:
                    shapes.append(((i,), [(z,) for z in range(start, start + width)]))
    for block in [(0, 1), (2, 3), (0, 1, 2, 3)]:
        shapes.append((block, list(product(*(range(sizes[i]) for i in block)))))
    cells = 0
    for block, rows in shapes:
        others = [i for i in range(4) if i not in block]
        # Both uses of the same D and both tags contribute columns to this matrix.
        for fixed, partner, side, tag in product(
                product(*(range(sizes[i]) for i in others)), words, range(2), range(2)):
            vals = []
            for row in rows:
                v = [None] * 4
                for i, z in zip(block + tuple(others), row + fixed):
                    v[i] = z
                v = tuple(v)
                vals.append(lang[(v, partner, tag) if side == 0 else (partner, v, tag)])
            assert vals.count(False) <= 1
            # All-one columns, then a rectangle per position and letter.
            missing = None if all(vals) else rows[vals.index(False)]
            for row, val in zip(rows, vals):
                covered = missing is None or any(
                    row[j] == z and missing[j] != z
                    for j, i in enumerate(block) for z in range(sizes[i])
                )
                assert covered == val
                cells += 1
    # The product D AND D has one column per top OR tag. The root has one.
    assert len({p[-1] for p in lang}) == 2
    return len(shapes) + 2, cells + 2 * len(lang)


def main():
    outputs = [data(x) for x in range(full)]
    union = {(v, w): support(v) | support(w) for v, w in product(words, repeat=2)}
    # A cheap full producer consists of a D invocation and a positive literal.
    useful = [1 << i for i in (1, 3, 4, 5, 7, 9)]
    cheap = enabled(support(v) | b for v in words for b in useful)
    assert all(cheap[x] == f for x, (_, _, _, f) in enumerate(outputs))
    assert any(d and not f for d, _, _, f in outputs)
    assert any(f and not a for _, a, _, f in outputs)
    d_producer = enabled(support(v) for v in words)
    assert all(d_producer[x] == d for x, (d, _, _, _) in enumerate(outputs))
    for i, j in product(range(1, 4), repeat=2):
        _, a, g, f = outputs[union[orientation(i, 0), orientation(j, 0)]]
        assert f and a == g == (i != j)
    total = 0
    for truth in product((0, 1), repeat=3):
        h = (0,) + truth
        lang = {p: bool(language(h, *p)) for p in pairs}
        # Forget the tag. This language depends only on the filled support.
        merged = {(v, w, t): lang[v, w, 0] or lang[v, w, 1] for v, w, t in pairs}
        tab = {}
        for (v, w, _), val in merged.items():
            assert tab.setdefault(union[v, w], val) == val
        for relation in [lang, merged]:
            count, cells = matrices(relation)
            total += cells
            branches = [enabled(union[v, w] for v, w, t in pairs
                                if t == side and relation[v, w, t]) for side in range(2)]
            for x, (_, a, _, f) in enumerate(outputs):
                j = branches[0][x] or branches[1][x]
                assert f == (a or j)
            for w in range(1, 4):
                x = support(orientation(w, 0))
                if relation is lang:
                    assert branches[h[w]][x] and not branches[1 - h[w]][x]
                x = support(orientation(w, 1))
                assert (branches[0][x] or branches[1][x]) == h[w]
    print("raw words, tag maps, variants, physical nodes, cells", full, 8, 2, count, total)


def high():
    """Check the cofactor test on every split of a true support, including overlap."""
    def reports(x):
        # Bits record 0 and 1, in that order, for each edge.
        left = (int(bool(x & 0b001101)), int(bool(x & 0b110010)))
        right = (int(bool(x & 0b01010100)), int(bool(x & 0b10101000)))
        return left + right + (int(bool(x & (1 << 9))),)

    codes = [reports(x) for x in range(full)]
    outputs = [data(x) for x in range(full)]
    count = 0
    for i, j in product(range(full), repeat=2):
        _, a, g, f = outputs[i | j]
        if not f:
            continue
        used = [u | v for u, v in zip(codes[i], codes[j])]
        assert a == g == bool((used[0] and used[1]) or (used[2] and used[3]) or used[4])
        count += 1
    print("true ordered support splits", count)


if __name__ == "__main__":
    main()
    high()
