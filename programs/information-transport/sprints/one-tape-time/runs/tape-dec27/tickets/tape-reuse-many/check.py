"""Finite checks for the line orders and cross-tile grouping. Python 3.10+."""

from itertools import product
from random import Random


def mul(a, b, modulus):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a.bit_length() == modulus.bit_length():
            a ^= modulus
    return out


def geometry(q, modulus):
    field = range(q)
    points = q * q
    table = [[mul(a, y, modulus) for y in field] for a in field]
    for a in field:
        for b in field:
            assert table[a][b] == table[b][a]
        if a:
            assert sorted(table[a]) == list(field)

    # Offsets use the low component y. The remainder, if present, is fixed.
    lines = []
    slopes = set()
    for a in field:
        for z in field:
            lines.append(sum(1 << ((z ^ table[a][y]) * q + y) for y in field))
        for shift in field:
            image = [(v ^ shift ^ table[a][y]) * q + y
                     for v in field for y in field]
            assert all(image[image[i]] == i for i in range(points))
            slopes.add((image[0], image[1]))
            for v in field:
                expected = lines[a * q + (v ^ shift)]
                assert sum(1 << p for p in image[v * q:(v + 1) * q]) == expected
    assert len(slopes) == len(set(lines)) == points

    def check(mask):
        d = mask.bit_count()
        tally = [(mask & line).bit_count() for line in lines]
        assert sum(tally) == q * d
        assert sum((q * t - d) ** 2 for t in tally) <= q ** 3 * d
        if 4 * d <= points:
            assert 2 * q * tally.count(q) < points

    if q <= 4:
        for subset in range(1 << points):
            check(subset)
        return 1 << points
    rng = Random(q)
    for _ in range(256):
        check(rng.getrandbits(points))
        # Include sets containing whole lines, up to density one quarter.
        i = rng.randrange(1 + q // 4)
        check((1 << (q * i)) - 1)
        check(rng.choice(lines) | rng.choice(lines))
    return 3 * 256


def grouping():
    # Old heads for eight advances, two pauses and final-marker work.
    advances = [0, 1, 3, 4, 5, 7, 8, 9]
    chunks = [(0, 1), (1, 3), (3, 6), (6, 8)]
    tests = simultaneous = interleaved = 0
    for moves in product((-1, 0, 1), repeat=8):
        head = [0]
        for step in (*moves, -1, 1, -1, 1):
            head.append(head[-1] + step)
        for width in (1, 2, 3):
            all_crossings = 0
            for offset in range(width):
                tiles = [(p + offset) // width for p in head]
                crossing = {i for i, (a, b) in enumerate(zip(tiles, tiles[1:])) if a != b}
                all_crossings += len(crossing)
                good = []
                for lo, hi in chunks:
                    owners = {tiles[t] for t in advances[lo:hi]}
                    if len(owners) == 1:
                        good.append((owners.pop(), lo, hi))
                good.sort()
                assert len(chunks) - len(good) <= len(crossing)
                for k in (1, 2, 3):
                    tests += 1
                    groups = len(good) // k
                    assert len(chunks) <= len(crossing) + k * (groups + 1)
                    marks = {advances[hi-1] for i, (tile, _, hi) in enumerate(good)
                             if (i+1) % k == 0 and i+1 < len(good) and good[i+1][0] == tile}
                    assert len(marks) <= groups
                    simultaneous += bool(marks & crossing)
                    assert len(marks | crossing) + 1 <= len(crossing) + groups + 1
                    windows = {}
                    for i, (tile, lo, hi) in enumerate(good):
                        for t in advances[lo:hi]:
                            serial = sum(p < t and tiles[p] == tile for p in marks)
                            assert windows.setdefault((tile, serial), i // k) == i // k
                    seq = [i // k for i in sorted(range(len(good)), key=lambda i: good[i][1])]
                    interleaved += any(seq[i] == seq[j] != seq[i+1]
                                       for i in range(len(seq)-2) for j in range(i+2, len(seq)))
            assert all_crossings == sum(map(abs, moves)) + 4
    assert simultaneous and interleaved
    return tests, simultaneous, interleaved


if __name__ == "__main__":
    counts = [geometry(1 << d, p) for d, p in enumerate((3, 7, 11, 19, 37), 1)]
    print("point sets checked for field sizes 2 through 32", counts)
    print("groupings, including simultaneous events and interleavings", grouping())
