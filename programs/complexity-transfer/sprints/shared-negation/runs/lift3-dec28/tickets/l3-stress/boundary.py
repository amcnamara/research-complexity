"""Finite circuit checks. No large instances. Run with Python 3.12+."""
from functools import lru_cache
from itertools import product
from random import Random


def dot(a, z):
    return (a & z).bit_count() % 2


@lru_cache(None)
def sides(d):
    """Bit masks of points violating each equation, including constant forms."""
    return tuple(sum(1 << x for x in range(1 << d) if dot(a, x) != b)
                 for a in range(1 << d) for b in range(2))


def score(d, n):
    return sum(n >= (2 << d) - (1 << (d-r)) for r in range(d+1))


def decode(d, mask):
    q = [int(bool(mask & side)) for side in sides(d)]
    total = sum(q)
    rank = score(d, total)
    assert bool(rank) == bool(mask)
    if not mask:
        return 0, 0
    hull = (1 << (1 << d)) - 1
    for bit, side in zip(q, sides(d)):
        negative = score(d, total-bit) >= rank
        assert negative == (not bit)
        if negative:
            hull &= ~side
    assert hull.bit_count() == 1 << (rank-1)
    assert hull & mask == mask
    return rank, hull


def independent_hull(mask):
    if not mask:
        return 0
    anchor = (mask & -mask).bit_length()-1
    points = {anchor}
    for x in range(mask.bit_length()):
        if mask >> x & 1:
            points |= {z ^ anchor ^ x for z in points}
    return sum(1 << z for z in points)


def selector(D, value):
    flags = [True]
    for j in reversed(range(D.bit_length())):
        tests = [value >= (2*i+1) << j for i in range(len(flags))]
        yes = any(f and t for f, t in zip(flags, tests))
        no = not yes
        flags = [f and branch for f in flags for branch in (no, yes)]
    assert sum(flags) == 1 and flags[value]


def horizontal_row(row, n):
    # Address order at each vertex is left, right, up, down.
    mask = 0
    for boundary in range(1 << (2*n)):
        live = {(0, 0), (1, 1)}  # incoming value at first site, current left bit
        for x, allowed in enumerate(row):
            vertical = ((boundary >> x & 1) << 2) | ((boundary >> (x+n) & 1) << 3)
            live = {(first, right) for first, left in live for right in (0, 1)
                    if allowed >> (vertical | left | (right << 1)) & 1}
        if any(a == b for a, b in live):
            mask |= 1 << boundary
    return mask


def check_torus():
    rng = Random(2048)
    counts = [0, 0]
    ranks = set()
    n = 3
    # Three horizontal cycles. The 9 vertical edge bits give 512 joint choices.
    strings = tuple(tuple(x[(y-1) % n] | x[y] << n for y in range(n))
                    for x in product(range(1 << n), repeat=n))
    for positive in (0, 1):
        for case in range(400):
            value = [rng.randrange(2 if positive else 4) for _ in range(2*n*n)]
            data = []
            for y in range(n):
                row = []
                for x in range(n):
                    e = y*n+x
                    incident = [y*n+(x-1) % n, e, n*n+(y-1) % n*n+x, n*n+e]
                    edits = rng.randrange(65536) if case % 2 else 0
                    if positive:
                        actual = sum(value[j] << i for i, j in enumerate(incident))
                        allowed = edits | (1 << actual)
                    else:
                        allowed = sum(1 << z for z in range(16)
                                      if sum((value[j] >> (z >> i & 1)) & 1
                                             for i, j in enumerate(incident)) % 2 == (e == 0))
                        allowed &= ~edits
                    row.append(allowed)
                mask = horizontal_row(row, n)
                rank, hull = decode(2*n, mask)
                assert hull == independent_hull(mask)
                data.append((rank, hull))
            if all(r for r, _ in data):
                total = sum(r-1 for r, _ in data)
                ranks.add(total)
                selector(2*n*n, total)
                counts[positive] += 1
            decision = any(all(hull >> z & 1 for z, (_, hull) in zip(s, data)) for s in strings)
            assert decision == positive
    assert min(counts) > 0
    print("torus words 800, no empty lists (negative, positive)", counts, "ranks", sorted(ranks))


if __name__ == "__main__":
    tested = 0
    for d in range(5):
        for mask in range(1 << (1 << d)):
            assert decode(d, mask)[1] == independent_hull(mask)
            tested += 1
    print("lists", tested)
    for D in range(130):
        for x in range(D+1):
            selector(D, x)
    print("selector paths", sum(range(1, 131)))
    check_torus()
