"""Finite checks of the one-sided coloring transfer and signed source (12)."""
from itertools import product


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


def colors():
    n = 6
    pool = (1, 2, 3)
    inside = sum(1 << i for i in pool)
    counts = [0] * 5
    for limit in range(1, len(pool)+1):
        for width in range(1, n//2+2):
            h = min(limit, width)
            band = [x for x in range(1 << n)
                    if n//2 <= x.bit_count() < n//2+width]
            yes = [x for x in band if x & 1 or (x & inside).bit_count() > limit]
            no = [y for y in band if y not in yes]
            for y in no:
                options = 0
                # A full three-color family suffices on this small pool.
                for cols in product(range(3), repeat=3):
                    color = dict(zip(pool, cols, strict=True))
                    on = [i for i in pool if y >> i & 1]
                    occupied = {color[i] for i in on}
                    if len(occupied) < len(on):
                        continue
                    options += 1
                    for used in subsets(sum(1 << c for c in occupied)):
                        if used.bit_count() > h:
                            continue
                        erase = sum(1 << i for i in pool if used >> color[i] & 1)
                        v = y & ~erase
                        assert (y ^ v).bit_count() == used.bit_count()
                        for x in yes:
                            if x & erase:
                                continue
                            counts[0] += 1
                            assert x & ~v == x & ~y
                            if used.bit_count() >= width:
                                assert x.bit_count() > v.bit_count()
                                counts[1] += 1
                                continue
                            if used.bit_count() == limit:
                                assert not v & inside
                                counts[2] += 1
                            for i in pool:
                                if not (v & ~x) >> i & 1:
                                    continue
                                cell = sum(1 << j for j in pool if color[j] == color[i])
                                assert not cell & erase
                                if cell & x:
                                    assert not cell & x & y
                                    counts[3] += 1
                                else:
                                    assert used.bit_count() < h
                                    assert v & ~cell == v ^ (1 << i)
                                    assert not (erase | cell) & x
                                    counts[4] += 1
                assert options
    assert all(counts)
    print("Valid states, weight exits, exhaustion, collision exits, fresh colors", counts)


def factor(w, j, bit):
    return [w >= j, bit or w >= j+1, w < j+1]


def circuit():
    forced = ties = 0
    for limit in range(17):
        for w in range(18):
            for bit in (False, True):
                terms = [j for j in range(limit+1) if all(factor(w, j, bit))]
                assert (w > limit or bool(terms)) == (bit or w > limit)
                if w > limit or not bit:
                    continue
                assert terms == [w]
                for z in range(w, limit+1):
                    factors = factor(z, w, False)
                    if w < z:
                        assert factors == [True, True, False]
                        forced += 1
                    else:
                        assert factors == [True, False, True]
                        ties += 1
    print("Forced negative factors and forced ties", forced, ties)


if __name__ == "__main__":
    colors()
    circuit()
