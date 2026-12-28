"""Exercise the recoding interface, using a synthetic four-phase background.

The fixture is deliberately independent of Kari's tile list. It tests spacing,
corner, truncation, copiable carries and capacity, without testing aperiodicity.
"""

from itertools import product

TOP, LEFT, ORIGIN = (31, 31, 203, 4), (3, 2, 3, 211), 250
MODES = ((2, 1), (1, 3))
RECORDS = list(product(range(1, 7), MODES, range(-1, 3), range(-1, 3)))
assert len(RECORDS) == 192


def interior(west, north):
    return (11 * west + 13 * north + 37) % 256


def encode(w):
    n = w // 2
    tiles = {}
    for j, i in product(range(n), repeat=2):
        if not i and not j:
            t = ORIGIN
        elif not j:
            t = TOP[(i - 1) % 4]
        elif not i:
            t = LEFT[(j - 1) % 4]
        else:
            t = interior(tiles[i - 1, j], tiles[i, j - 1])
        tiles[i, j] = t

    data = {}
    for y, x in product(range(w), repeat=2):
        k = x % 2 + 2 * (y % 2)
        t = tiles.get((x // 2, y // 2))
        data[x, y] = 0 if t is None else (t // 4**k) % 4 - 1

    out = {}
    for x, y in data:
        if x and y:
            digit = 1 + (x % 2) + 2 * (y % 2)
        else:
            s = x + y
            phase = (s // 2 - 1) % 4 if 2 <= s < 2 * n else 0
            digit = 1 + (s % 2) + 2 * ((phase >> (s % 2)) & 1)
        out[x, y] = digit, MODES[0], data[x, y], data.get((x + 1, y), 0)
    return out


def valid(w, r):
    # Read phases from the digits, anchoring offsets at the two input cuts.
    off, bit = {}, {}
    for (x, y), (d, mode, a, b) in r.items():
        if d > 4 or mode != MODES[0]:
            return False
        lo, hi = (d - 1) % 2, (d - 1) // 2
        if y == 0:
            off[x, y] = lo, 0
        elif x == 0:
            off[x, y] = 0, lo
        else:
            off[x, y] = lo, hi
        bit[x, y] = hi if x == 0 or y == 0 else 0
        i, j = off[x, y]
        if (x == 0 and i) or (y == 0 and j):
            return False
        if b != (r[x + 1, y][2] if x + 1 < w else 0):
            return False
        if (not i and x == w - 1) or (not j and y == w - 1):
            if a or bit[x, y]:
                return False
    for (x, y), (i, j) in off.items():
        if x and off[x - 1, y] != (1 - i, j):
            return False
        if y and off[x, y - 1] != (i, 1 - j):
            return False

    tiles, phase = {}, {}
    for (x, y), coord in off.items():
        if coord != (0, 0) or max(x, y) == w - 1:
            continue
        word = [r[x, y][2], r[x + 1, y][2], r[x, y + 1][2], r[x + 1, y + 1][2]]
        t = tiles[x, y] = sum((a + 1) << (2 * k) for k, a in enumerate(word))
        if not x and not y:
            if t != ORIGIN or bit[0, 0] or bit[1, 0] or bit[0, 1]:
                return False
        elif not y:
            phase[x, y] = bit[x, y] + 2 * bit[x + 1, y]
            if t != TOP[phase[x, y]]:
                return False
        elif not x:
            phase[x, y] = bit[x, y] + 2 * bit[x, y + 1]
            if t != LEFT[phase[x, y]]:
                return False
    for (x, y), p in phase.items():
        prev = (x - 2, y) if x else (x, y - 2)
        if p != (phase.get(prev, -1) + 1) % 4:
            return False
    return all(not x or not y or t == interior(tiles[x - 2, y], tiles[x, y - 2])
               for (x, y), t in tiles.items())


def main():
    assert {sum((c + 1) * 4**k for k, c in enumerate(word))
            for word in product(range(-1, 3), repeat=4)} == set(range(256))
    # Sites consulted for checking adjacent blocks from the inner column/row.
    for width, height, x, y in [(2, 2, 0, 0), (4, 2, 1, 0), (2, 4, 0, 1)]:
        assert max(abs(i - x) + abs(j - y)
                   for i in range(width) for j in range(height)) <= 3
    trials = 0
    for w in list(range(1, 18)) + [63, 64, 65]:
        r = encode(w)
        assert valid(w, r)
        if w <= 7:
            for key in r:
                old = r[key]
                for candidate in RECORDS:
                    r[key] = candidate
                    assert valid(w, r) == (old == candidate)
                    trials += 1
                r[key] = old
    print("256 codewords, 20 sides, single-record trials", trials)


if __name__ == "__main__":
    main()
