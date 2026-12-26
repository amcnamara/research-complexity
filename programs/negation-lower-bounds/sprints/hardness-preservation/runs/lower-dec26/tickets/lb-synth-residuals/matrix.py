"""Finite checks of (13), the slice split and the projection bound.

Two disjoint raw words and two regional words of two bits. Both regional
words use the other word for the context. All rows are admissible in
this small test. These marks test deterministic claims only.
"""

from itertools import combinations, product


def word(x, i):
    return x >> (2 * i) & 3


def context(y, i):
    return word(y, 1 - i).bit_count() % 3


def marked(t, u, v):
    return v == (u + t) % 4


def raw(a, u, positive):
    if positive:
        return bool(a & ~u)
    return bool(u & ~a)


def regional(y, i, t, v):
    return word(y, i) != v or context(y, i) != t


def check_scalar():
    # The first field prime above the largest unreduced value.
    b, prime = 4, 13
    count = 0
    for i, t, v in product(range(2), range(3), range(4)):
        offset = (b + 1) * v.bit_count()
        coeff = [
            (b + 1) * (-1 if v >> (j % 2) & 1 else 1) if j // 2 == i else 1
            for j in range(4)
        ]
        reject = {(s - offset) % prime for s in range(b + 1) if s % 3 == t}
        for y in range(16):
            total = sum(c for j, c in enumerate(coeff) if y >> j & 1) % prime
            assert (total not in reject) == regional(y, i, t, v)
            count += 1
    return count


def accepted(x, y, positive):
    for i in range(2):
        for u in range(4):
            if marked(context(y, i), u, word(y, i)) and not raw(word(x, i), u, positive):
                return False
    return True


def check_rectangles(positive):
    # With a permutation of four columns every 3 by 3 box contains a mark.
    R = 3
    sets = list(combinations(range(4), R))
    for t, rows, cols in product(range(3), sets, sets):
        assert any(marked(t, u, v) for u in rows for v in cols)

    universe = range(16)
    weight = 4
    values = {(x, y): accepted(x, y, positive) for x, y in product(universe, repeat=2)}
    # For each raw factor, include every possible column. All rectangles
    # correct only on this slice are subrectangles of one of these.
    columns = [
        sum(1 << y for y in universe if x.bit_count() + y.bit_count() != weight or values[x, y])
        for x in universe
    ]
    maximal = [(1 << len(universe)) - 1]
    pieces = offslice = fixes = 0
    seen = set()
    for mask in range(1, 1 << len(universe)):
        low = mask & -mask
        ys = maximal[mask ^ low] & columns[low.bit_length() - 1]
        maximal.append(ys)
        # Only the projection onto each weight class matters. Cache
        # repeated fibers to keep the exhaustive check inexpensive.
        for j in range(weight + 1):
            rowmask = mask & BY_WEIGHT[j]
            colmask = ys & BY_WEIGHT[weight - j]
            if not rowmask or not colmask:
                continue
            pieces += 1
            if (rowmask, colmask) in seen:
                continue
            seen.add((rowmask, colmask))
            xs = [x for x in universe if rowmask >> x & 1]
            bs = [y for y in universe if colmask >> y & 1]
            assert all(values[x, y] for x, y in product(xs, bs))
            for flags in {(context(y, 0), context(y, 1)) for y in bs}:
                cs = [y for y in bs if (context(y, 0), context(y, 1)) == flags]
                use_raw = []
                for i in range(2):
                    rows = {word(x, i) for x in xs}
                    cols = {word(y, i) for y in cs}
                    assert not any(marked(flags[i], u, v) for u, v in product(rows, cols))
                    assert min(len(rows), len(cols)) < R
                    use_raw.append(len(rows) < R)
                selected = {
                    tuple(word(x if use_raw[i] else y, i) for i in range(2))
                    for x, y in product(xs, cs)
                }
                assert len(selected) <= (R - 1) ** 2
                fixes += 1
        if not offslice:
            offslice = any(
                not values[x, y] and x.bit_count() + y.bit_count() != weight
                for x, y in product(universe, repeat=2) if mask >> x & 1 and ys >> y & 1
            )
    assert offslice
    print("positive" if positive else "negative", "row factors", len(maximal) - 1,
          "nonempty weight pieces", pieces, "distinct", len(seen),
          "context pieces checked", fixes)


BY_WEIGHT = [sum(1 << x for x in range(16) if x.bit_count() == j) for j in range(5)]

if __name__ == "__main__":
    print("scalar evaluations", check_scalar())
    for sign in (True, False):
        check_rectangles(sign)
