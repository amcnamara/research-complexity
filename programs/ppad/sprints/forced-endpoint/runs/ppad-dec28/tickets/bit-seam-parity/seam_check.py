"""Use the pinned seam-samples routines via the replay command in evidence.md."""
from itertools import product
from math import comb
from compact import Adversary, orders
from gaps import width
from grid import assemble, inspect, lift
from rectangle import binary_degree


def coefficient_degree(m, x):
    return max(i for i in range(1, m+1) if comb(i-1, x) % 2)


def read(n, x, y, U, supplied, order):
    L = 128*n
    H = 9*L
    assert 1 <= x+y+1 <= width(U)
    game = Adversary(L, n, x+y+1)
    # Crucial change from the centred game. Keep D in [-x, y+1].
    game.reserve = (y+1, x)
    if order is None:
        sites = list(range(1, H))
    else:
        sites = list(orders(H))[order]
    seed = 1+sum(sum(row) for row in supplied)
    for k in range(H-1-U):
        site = sites.pop(seed % len(sites)) if order is None else sites[k]
        label = game.read(site)
        assert label == game.read(site)
        seed = (67*seed+site+23*label) % H
    assert len(game.sites) == H+1-U
    return game


def slot(n, H, i, v):
    sign = 1 if i < n else -1
    right = (sign == 1) == bool(v)
    return (H-1 if right else 1, 7+3*i, int(not right), sign)


def geometry(n, signs, U, order):
    # A pair in signs is (sign, right-side flag).
    H = 9*128*n
    t = len(signs)
    u = sum((s == 1) == bool(side) for s, side in signs)
    X, Y = n-1-u, n-1-t+u
    assert min(X, Y) >= 0
    w = min(2*n-1-t, width(U))
    j = min(binary_degree(X, Y), w)
    x = next(i for i in range(max(0, w-1-Y), min(w-1, X)+1)
             if coefficient_degree(w, i) == j)
    y = w-1-x
    votes = [None]*(2*n-1)
    supplied = []
    for s, side in signs:
        i = next(i for i, v in enumerate(votes) if v is None and (i < n) == (s == 1))
        votes[i] = int((s == 1) == bool(side))
        supplied.append(slot(n, H, i, votes[i]))
    assert [(s, int(a >= H//2)) for a, _, _, s in supplied] == list(signs)
    rest = [i for i, v in enumerate(votes) if v is None]
    for i, v in zip(rest[:-w], [1]*(X-x)+[0]*(Y-y), strict=True):
        votes[i] = v
    free = rest[-w:]
    game = read(n, x, y, U, supplied, order)
    lifts = {D: game.realize(D)[0] for D in range(-x, y+2)}
    full_sum = dual = 0
    for assignment in product((0, 1), repeat=w):
        k = sum(assignment)
        D = k-x
        for i, v in zip(free, assignment, strict=True):
            votes[i] = v
        cols, _ = assemble(n, votes, lifts[D])
        actual = inspect(cols)
        # Equality checks every unselected indicator, including both
        # signs on every cell outside the slot set.
        assert actual == {slot(n, H, i, v) for i, v in enumerate(votes)}
        assert set(supplied) <= actual
        assert sum(s for a, _, _, s in actual if a >= H//2) == D
        assert sum(s == 1 for *_, s in actual) == n
        assert all(cols[H//2][label] >> i & 1 for i, label in game.colours.items())
        seam = [next(c for c, mask in enumerate(cols[H//2]) if mask >> h & 1)
                for h in range(H+1)]
        assert lift(seam) == lifts[D]
        full_sum += (-1)**(w-k)*int(D > 0)
        if k <= j:
            dual += (-1)**(j-k)*comb(w-k, j-k)*int(D > 0)
    assert full_sum == (-1)**(w-x-1)*comb(w-1, x)
    assert dual == (-1)**(j-x-1)*comb(w, j)*comb(j-1, x)
    assert dual % 2 and (full_sum % 2 == int(w == j))
    print(n, signs, U, 'reserve', game.reserve, 'degrees', w, j,
          'pairings', full_sum, dual)
    return 2**w, (2**w)*2*H**2


def reserves():
    total = walks = frozen = 0
    n = 4
    H = 9*128*n
    for order in (None, 0, 1, 2, 3, 4, 5, 6):
        for x, y in product(range(n), repeat=2):
            d = x+y+1
            U = (3*d-1)//2
            game = read(n, x, y, U, (), order)
            assert width(U) == d
            total += 1
            frozen += game.force is not None
            for D in range(-x, y+2):
                game.realize(D)
                walks += 1
    print(total, "asymmetric or centred transcripts,", frozen, "frozen,", walks, "walks")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    cases = [
        (1, (), 1, None),
        (3, ((1, 1), (1, 1)), 4, None),
        (3, ((1, 1), (-1, 1)), 4, 0),
        (3, ((-1, 1), (-1, 1)), 4, 1),
        (3, ((-1, 0), (1, 0)), 5, 2),
        (4, (), 9*128*4-1, None),
        (4, ((1, 0), (-1, 0)), 6, 6),
        (5, (), 9, 0),
    ]
    grids = triangles = 0
    for case in cases:
        g, t = geometry(*case)
        grids += g
        triangles += t
    print(grids, 'grids,', triangles, 'triangle tests')
    reserves()
