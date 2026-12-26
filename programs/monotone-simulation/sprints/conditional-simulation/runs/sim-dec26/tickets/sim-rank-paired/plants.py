"""Finite controls for the matched blocks and common-neighbor comparison."""
from itertools import combinations, product
from math import comb
from random import Random


def add(rows, i, j):
    assert i != j and not (rows[i] >> j & 1)
    rows[i] |= 1 << j
    rows[j] |= 1 << i


def clique(v, h):
    rows = [0] * v
    for i, j in combinations(range(h), 2):
        add(rows, i, j)
    return rows


def qualified(rows, h):
    return sum((rows[i] >> j & 1) and (rows[i] & rows[j]).bit_count() >= h - 2
               for i, j in combinations(range(len(rows)), 2))


def weight(rows):
    return sum(map(int.bit_count, rows)) // 2


def outsider_bound(rows, h):
    return max((rows[i] & rows[j]).bit_count()
               for j in range(h, len(rows)) for i in range(j))


def blocks(v):
    # Reduced parameters test the moves, without the asymptotic prefix lemma.
    b, g, t = 2, 6, 2
    d = g * t
    h = (v + 1) // 2
    assert v - h == 16 * d
    core = comb(h, 2)
    w0 = core + 4 * d * (h - 1)
    a = [range(4 + j * d, 4 + (j + 1) * d) for j in range(2)]
    rect = [range(h + j * d, h + (j + 1) * d) for j in range(4)]
    dummy = h - 1
    start = h + 4 * d
    banks = [range(start + j * (3 * d + 3), start + (j + 1) * (3 * d + 3))
             for j in range(3)]
    assert banks[-1].stop <= v
    rows = clique(v, h)
    choices = {dummy: iter(banks[2])}
    for i in (*a[0], *a[1]):
        choices[i] = iter(range(start, v))
    for j, side in enumerate(rect):
        for i in side:
            for c in range(4 + 2 * d, h):
                add(rows, i, c)
            choices[i] = iter(banks[j % 2])
            for _ in range(2 * d + 3):
                add(rows, i, next(choices[i]))
    assert weight(rows) == w0
    # A dense score per comparison. On equal degrees its direct gap is
    # w times 1, 2 or 0, including saturation above the last cutoff.
    rng = Random(20261226 + v)
    labels = list(range(v))
    rng.shuffle(labels)

    def gap(e, test):
        i, j = sorted(labels[x] for x in e)
        w = 1 + (i * 269 + j * 11 + i * j * (test + 1)) % 113
        low = h - 1 + (i + j + 7 * test) % d
        high = low + 1 + (i * j + test) % d
        return w * (1 + (level >= low)) * (level < high)

    finish = 3 * g - 2 - 2 * b
    waiting = [dummy] * (finish * t)
    hit = 0
    for block in range(2 * d):
        level = h - 1 + block // 2
        side = block % 2
        A, P, Q = map(set, (a[side], rect[2 * side], rect[2 * side + 1]))
        assert all(rows[i].bit_count() == level for i in A | P | Q)
        for step in range(t):
            index = block * t + step
            assert weight(rows) == w0 + index * (3 * g - b)
            old = list(map(int.bit_count, rows))
            e = min(combinations(sorted(A), 2),
                    key=lambda e: sum(gap(e, c) for c in range(b)))
            A.difference_update(e)
            for i in e:
                add(rows, i, next(choices[i]))
            for c in range(b):
                free = ((i, j) for i, j in product(sorted(P), sorted(Q))
                        if not (rows[i] >> j & 1))
                z = max(free, key=lambda z: gap(z, c))
                assert gap(z, c) >= gap(e, c)
                hit += gap(e, c) > 0
                i, j = z
                assert old[i] == old[j] == level
                add(rows, i, j)
                P.remove(i)
                Q.remove(j)
            for _ in range(finish):
                i = waiting.pop()
                add(rows, i, next(choices[i]))
            assert qualified(rows, h) == core
            i, j = e
            rows[i] ^= 1 << j
            rows[j] ^= 1 << i
            assert weight(rows) == w0 + (index + 1) * (3 * g - b) - 1
            assert all(row.bit_count() >= x for row, x in zip(rows, old))
            assert qualified(rows, h) < core
            # The old high-endpoint count already overaccepts on core
            # and rectangle vertices alone.
            assert min(row.bit_count() for row in rows[:start]) >= h - 1
            mask = (1 << start) - 1
            assert sum((row & mask).bit_count() for row in rows[:start]) > 2 * core
            add(rows, *e)
        assert not waiting
        waiting = sorted(A | P | Q)
        assert len(waiting) == t * finish
    assert hit > 0
    print(v, 2 * d * t, "deletions,", hit, "positive direct losses covered")


def noisy(v):
    h = (v + 1) // 2
    rows = clique(v, h)
    outside = range(h, v)
    rng = Random(437 + v)
    pairs = list(combinations(outside, 2))
    for i, j in rng.sample(pairs, len(pairs) // 2):
        add(rows, i, j)
    for i in range(h):
        for j in rng.sample(outside, len(outside) // 2):
            add(rows, i, j)
    bound = outsider_bound(rows, h)
    assert bound < h - 2 and qualified(rows, h) == comb(h, 2)
    print(v, "noisy maximum outsider codegree", bound, "below", h - 2)


def failures():
    for j in range(3, 26):
        v, h = 4 * j, 2 * j
        rows = [0] * v
        for i, k in combinations(range(v), 2):
            if i // j != k // j:
                add(rows, i, k)
        assert qualified(rows, h) == 6 * j * j > comb(h, 2)
        assert qualified(clique(v, h), h) == comb(h, 2) < comb(h, 2) + j * j
    print("23 balanced four-partite and 23 isolated clique examples")


if __name__ == "__main__":
    assert __debug__
    for size in (384, 385):
        blocks(size)
    for size in (512, 513):
        noisy(size)
    failures()
