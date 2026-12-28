"""Check the open-square dictionary and the bound on possible lower neighbours."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

CARRIES = range(-1, 3)
MODES = ((2, 1), (1, 3))
DIGITS = range(1, 7)
DEAD = 0


def tile(record):
    u, pair, a, b = record
    p, q = pair
    v, r = divmod(p * u + a - b, q)
    south = v if not r and v in DIGITS else DEAD
    return u, (pair, a), south, (pair, b)


def dictionary():
    records = list(product(DIGITS, MODES, CARRIES, CARRIES))
    tiles = {r: tile(r) for r in records}
    assert len(set(tiles.values())) == 192
    for x, y in product(records, repeat=2):
        u, (p, q), a, b = x
        v, pair, c, _ = y
        assert (tiles[x][2] == tiles[y][0]) == (p*u - q*v == b-a)
        assert (tiles[x][3] == tiles[y][1]) == ((p, q) == pair and b == c)
    for t in tiles.values():
        assert sum(s[1] == t[3] for s in tiles.values()) == 192 // 8
    for u in DIGITS:
        assert sum(tile((u, MODES[0], a, b))[2] != DEAD
                   for a, b in product(CARRIES, repeat=2)) <= 15
        for a in CARRIES:
            assert sum(tile((u, MODES[1], a, b))[2] != DEAD for b in CARRIES) <= 2
    return list(tiles.values())


def compare(w, tiles):
    # Generate matching horizontal words. Each first west edge and every
    # last east edge is allowed. Keep dead south labels at the very bottom.
    by_west = defaultdict(list)
    for t in tiles:
        by_west[t[1]].append(t)
    words = Counter()

    def visit(north, south, east):
        if len(north) == w:
            words[north, south] += 1
            return
        for u, _, v, nxt in (tiles if east is None else by_west[east]):
            visit(north + (u,), south + (v,), nxt)

    visit((), (), None)
    assert words.total() == 6**w * 2 * 4**(w + 1)
    ends = Counter()
    for height in range(w):
        below = Counter()
        for (north, south), weight in words.items():
            below[south] += weight * (ends[north] if height else 1)
        ends = below
    a = ends.total()
    live = sum(weight for south, weight in ends.items() if DEAD not in south)
    bound = (Fraction(15, 16)**((w + 1)//2) + Fraction(1, 2)**w) / 2
    assert Fraction(live, a) <= bound
    print("width, free count, no dead south label", w, a, live)
    return a


if __name__ == "__main__":
    tiles = dictionary()
    assert [compare(w, tiles) for w in (1, 2, 3)] == [192, 73728, 113906688]
