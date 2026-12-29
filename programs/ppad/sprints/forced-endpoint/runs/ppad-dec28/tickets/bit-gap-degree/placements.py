"""Replay the sparse positions with the pinned grid and gap primitives."""
from itertools import combinations, product
from compact import Adversary
from gaps import width
from grid import add, inspect, join, lift, pack

# (sign, right)
TYPES = ((1, True), (-1, False), (1, False), (-1, True))


def address(H, i, group):
    sign, right = TYPES[group]
    return H-1 if right else 1, 7+3*i, int(not right), sign


def sparse(n, placed, z):
    H, W = len(z)-1, (len(z)-1)//2
    exterior = [-1 if y <= 3 else -2 for y in range(H+1)]
    pulse = [2]*(H+1)
    add(pulse, 2, -1)
    left, right = pulse.copy(), [2]*(H+1)
    for i, group in placed:
        sign, side = TYPES[group]
        add(right if side else left, 6+3*i, -sign if side else sign)
    cols = [pack(exterior), pack(lift(pulse))]
    cols += join(lift(left), z, 3*n, W-13*n, W-2)
    other = join(z, lift(right), W-13*n, 3*n, W-1)
    assert cols[-1] == other[0] == pack(z)
    cols += other[1:]+[pack([0]*(H+1))]
    assert len(cols) == H+1
    return cols


def example(n, known, x, y, exhaustive):
    H = 9*128*n
    listed = tuple(enumerate(known))
    supplied = {address(H, *entry) for entry in listed}
    seed = 1+sum(sum(slot) for slot in supplied)
    length = x+y+1
    U = (3*length-1)//2
    assert width(U) == length
    game = Adversary(128*n, n, length)
    game.reserve = (y+1, x)
    sites = list(range(1, H))
    while len(sites) > U:
        site = sites.pop(seed % len(sites))
        label = game.read(site)
        assert label == game.read(site)
        seed = (67*seed+site+23*label) % H
    lifts = {D: game.realize(D)[0] for D in range(-x, y+2)}
    counts = rows = 0
    distinct = set()
    for k in range(1, n+1):
        for A, B in product(range(k+1), range(k)):
            full = A, B, k-A, k-1-B
            D = A-full[3]
            if D not in lifts or 3*abs(2*D-1) < 2*k-1:
                continue
            residual = [v-known.count(i) for i, v in enumerate(full)]
            if min(residual) < 0:
                continue
            rows += 1
            distinct.add((D, k))
            pools = []
            for group, size in enumerate(residual):
                start = len(known)+2*n*group
                choices = list(combinations(range(start, start+2*n), size))
                pools.append(choices)
            if exhaustive:
                selected = product(*pools)
            else:
                selected = {tuple(pool[j] for pool in pools) for j in (0, -1)}
            for choice in selected:
                placed = listed+tuple((i, g) for g, subset in enumerate(choice) for i in subset)
                cols = sparse(n, placed, lifts[D])
                actual = inspect(cols)
                assert actual == {address(H, *entry) for entry in placed}
                assert supplied <= actual
                assert sum(s == 1 for *_, s in actual) == k
                assert sum(s for c, _, _, s in actual if c >= H//2) == D
                assert all(cols[H//2][c] >> i & 1 for i, c in game.colours.items())
                counts += 1
    print(n, known, [-x, 1+y], rows, 'rows', len(distinct), 'winding-population pairs',
          counts, 'grids')
    return counts, counts*2*H*H


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    cases = [(2, (), 1, 1, True), (3, (), 2, 2, False)]
    cases.extend((2, (g,), 1, 1, True) for g in range(4))
    cases.extend((4, (g,), x, 3-x, False) for g, x in enumerate(range(4)))
    sizes = [example(*args) for args in cases]
    print(sum(a for a, _ in sizes), 'grids', sum(b for _, b in sizes), 'triangles')
