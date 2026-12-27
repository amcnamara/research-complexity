"""Exact finite controls for the edge split and affine budget in shift.md.

Run with python3 replay.py. All factor products are checked at unit shift.
Adding the one constant term 1-epsilon then works as a polynomial identity.
"""
from collections import Counter, defaultdict
from itertools import combinations


def syndrome(edges, word):
    out = 0
    for j, (u, v) in enumerate(edges):
        if (word >> j) & 1:
            out ^= (1 << u) | (1 << v)
    return out


def bridges(n, edges):
    """Return bridge index -> mask of one component after deleting that edge."""
    result = {}
    for i, (u, v) in enumerate(edges):
        active = 1 << u
        for _ in range(n):
            for j, (a, b) in enumerate(edges):
                pair = (1 << a) | (1 << b)
                if i != j and active & pair:
                    active |= pair
        if not (active >> v) & 1:
            result[i] = active
    return result


def fibers(n, edges):
    masks = bridges(n, edges)
    classes = defaultdict(list)
    for z in range(1 << len(edges)):
        classes[syndrome(edges, z)].append(z)
    for a, words in classes.items():
        assert not a.bit_count() % 2
        for j in range(len(edges)):
            ones = sum((w >> j) & 1 for w in words)
            if j in masks:
                assert ones == len(words) * ((a & masks[j]).bit_count() % 2)
            else:
                assert 2 * ones == len(words)
    return classes, masks


def spectrum(column):
    """Unnormalized Walsh transform. Character masks of size 0 or 1 are free."""
    values = list(column)
    step = 1
    while step < len(values):
        for i in range(0, len(values), 2 * step):
            for j in range(i, i + step):
                a, b = values[j], values[j + step]
                values[j], values[j + step] = a + b, a - b
        step *= 2
    return {i for i, value in enumerate(values) if value and i.bit_count() > 1}


def transition(word, i):
    return 2 * ((word & ((1 << i) - 1)).bit_count() % 2) + ((word >> i) & 1)


def factors(n, end):
    """Left functions and indices selected by each right word.

    end=1 gives the ordinary prefix decomposition, end=3 the two triangles.
    """
    columns = []
    targets = []
    if end > 1:
        for offset in (0, n - end):
            for b in range(1 << end):
                def block(x, offset=offset):
                    return (x >> offset) & ((1 << end) - 1)

                columns.append(lambda x, b=b, block=block: (block(x) ^ b).bit_count() // 2 * 2)
                targets.append(lambda y, b=b, block=block: block(y) == b)
    for i in range(end, n - end):
        for tag in range(4):
            columns.append(lambda x, i=i, tag=tag: 2 * (transition(x, i) == tag))
            targets.append(lambda y, i=i, tag=tag: transition(y, i) == (3 ^ tag))
    return columns, targets


def check_width(n, end, edges, forced):
    columns, targets = factors(n, end)
    rows = {x: [f(x) for f in columns] for x in range(1 << n) if x.bit_count() % 2}
    assert len(columns) == (4 * (n - 2) if end == 1 else 16 + 4 * (n - 6))
    for y in range(1 << n):
        if y.bit_count() % 2:
            continue
        active = [i for i, g in enumerate(targets) if g(y)]
        for x, row in rows.items():
            assert sum(row[i] for i in active) == (x ^ y).bit_count() - 1
    # If every charged Walsh mode belongs to a vertex star, excess is at
    # most the forced dimension. Full column space of the matrix gives equality.
    charged = set()
    raw = [rows[1 ^ syndrome(edges, z)] for z in range(1 << len(edges))]
    for col in zip(*raw):
        charged.update(spectrum(col))
    assert charged == forced
    return len(columns)


def stars(n, edges):
    return {sum(1 << j for j, edge in enumerate(edges) if v in edge)
            for v in range(n) if sum(v in edge for edge in edges) >= 2}


def small_controls():
    complete = list(combinations(range(4), 2))
    for mask in range(64):
        left = [e for j, e in enumerate(complete) if mask >> j & 1]
        right = [e for e in complete if e not in left]
        L, _ = fibers(4, left)
        R, _ = fibers(4, right)
        for charge in range(1, 16):
            if charge.bit_count() % 2 == 0:
                continue
            for z in range(64):
                x = charge ^ syndrome(left, z & ((1 << len(left)) - 1))
                y = syndrome(right, z >> len(left))
                # Direct violations, independent of the two partial maps.
                count = 0
                for v in range(4):
                    degree = sum((z >> j) & 1 for j, e in enumerate(left + right) if v in e)
                    count += (degree + (charge >> v)) % 2
                assert count == (x ^ y).bit_count()
        assert (len(L) == 8 and len(R) == 8) == (len(left) == 3 and
                len({v for e in left for v in e}) == len({v for e in right for v in e}) == 4)
    path = [(0, 1), (1, 2), (2, 3)]
    assert check_width(4, 1, path, stars(4, path)) == 8
    cycle = [(i, (i + 1) % 5) for i in range(5)]
    rest = sorted(set(combinations(range(5), 2)) - {tuple(sorted(e)) for e in cycle})
    for side in (cycle, rest):
        image, cut = fibers(5, side)
        assert len(image) == 16 and not cut and len(stars(5, side)) == 5
    star = [(0, i) for i in range(1, 5)]
    assert len(fibers(5, star)[1]) == 4 and len(stars(5, star)) == 1
    print("K4: 64 splits, 8 charges, 64 words. K5 cycle pair and star checked.")


def exchange(n):
    spine = {(i, i + 1) for i in range(n - 1)} | {(0, 2)}
    wrap, close = (0, n - 1), (n - 3, n - 1)
    common = {(i, i + 3) for i in range(n - 3)} | {(0, 4), (1, 5)}
    graph = spine | {wrap, close} | common
    assert len(graph) == 2 * n + 1
    assert max(Counter(v for edge in graph for v in edge).values()) <= 6
    for single in (wrap, close):
        left = sorted(spine | {single})
        right = sorted(graph - set(left))
        L, cuts = fibers(n, left)
        R, _ = fibers(n, right)
        assert len(L) == len(R) == 1 << (n - 1)
        assert {len(group) for group in L.values()} == {4}
        assert {len(group) for group in R.values()} == {2}
        forced = stars(n, left)
        assert len(forced) == n
        # Test the forced column space directly using all even columns.
        for i in range(n):
            mask = sum(1 << j for j, edge in enumerate(left) if i in edge)
            moment = {x: sum(((x ^ y).bit_count() - 1) * (1 - 2 * (y >> i & 1))
                             for y in R) for x in (1 ^ a for a in L)}
            assert spectrum([moment[1 ^ syndrome(left, z)]
                             for z in range(1 << len(left))]) == {mask}
        if single == wrap:
            assert not cuts
        else:
            assert len(cuts) == n - 5
            width = check_width(n, 3, left, forced)
    print(f"n={n}: left/right multiplicities 4/2, forced {n}, "
          f"two-triangle terms at shift one {width}, even words {len(R)}")


if __name__ == "__main__":
    small_controls()
    for size in range(6, 11):
        exchange(size)
