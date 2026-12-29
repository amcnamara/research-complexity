"""Fixed first addresses, common replies and all but one pivot read at the end."""
from random import Random

from collar import Paths, blank, left, shift, profile, inspect
from gap import pack
from grid import less


def window(a, first):
    L, U, H = 2*a+2, 3*a-1, 4*a
    calls = {x: [] for x in range(L, U+1)}
    for x, y in first:
        if L <= x <= U and 0 < y < H:
            calls[x].append(y)
    for X in range(L, U):
        if calls[X+1]:
            continue
        if not calls[X]:
            return X, None
        if X > L and len(calls[X]) == 1 and min(calls[X]+calls[X-1]) > a+2:
            return X, calls[X][0]
    weight = sum(1+(y <= a+2) for ys in calls.values() for y in ys)
    assert weight >= U-L
    return None


def fixed_rows(a, X, y0, profile_values, first):
    """Sparse (column, physical height, lift) constraints near the gap."""
    if y0 is None:
        return []
    return [(x, y, profile_values[y+(y <= y0)])
            for x, y in first if X-1 <= x <= X and 0 < y < 4*a]


def influences(H, sparse, column):
    # Distance transform along heights, without assuming the sparse
    # declarations already lie on a unit-step word.
    z = [-10*H]*(H+1)
    for x, y, h in sparse:
        dx = column-x
        for t in range(max(0, min(y, y-dx)), min(H, max(y, y-dx))+1):
            z[t] = max(z[t], h-abs(dx))
    for y in range(1, H+1):
        z[y] = max(z[y], z[y-1]-1)
    for y in reversed(range(H)):
        z[y] = max(z[y], z[y+1]-1)
    return z


def common(a, i, first, X, y0, B):
    H = 4*a
    top = list(profile(a, i, 1))
    assert all(h >= z for h, z in zip(top, profile(a)))
    R = X+2
    sparse = fixed_rows(a, X, y0, top, first)
    extra = influences(H, sparse, R)
    values = [max(-min(y, H-y, H-R), extra[y], max(top[y:y+R-B+1])-(R-B))
              for y in range(H+1)]
    orig = pack(values)
    table = less(values, H)
    suffix = []
    for x in range(R, H+1):
        m = H-x
        lo = table[H+1-m]
        hi = ((1 << (H+1))-1) ^ table[H+2+m]
        col = [v & ~(lo | hi) for v in orig]
        col[(2-m) % 3] |= lo
        col[(2+m) % 3] |= hi
        suffix.append(col)
    assert max(map(abs, values)) <= H-R
    return values, suffix


def complete(a, first, path, j, bg, spec):
    X, y0, B, far, suffix = spec
    H, W, R = 4*a, 2*a, X+2
    i = path[-1]
    base = list(profile(a) if j is None else profile(a, i, j))
    sparse = fixed_rows(a, X, y0, base, first)
    grid = [col.copy() for col in bg]
    for x in range(1, W):
        y = path[x]
        c = left(a, x, y)
        grid[x][c] ^= 1 << y
        grid[x][(c-shift(a, x, y)) % 3] |= 1 << y
    grid += [pack(base)]*(B-W+1)
    for x in range(B, R+1):
        extra = influences(H, sparse, x)
        h = [max(-min(y, H-y, H-x), extra[y],
                 max(base[y:y+x-B+1])-(x-B),
                 max(far[max(0, y+x-R):y+1])-(R-x)) for y in range(H+1)]
        assert h[0] == h[-1] == 0 and max(map(abs, h)) <= H-x
        assert all(abs(z-w) <= 1 for z, w in zip(h, h[1:]))
        assert all(h[y] == v for c, y, v in sparse if x == c)
        if x == B:
            assert h == base
        else:
            assert all(abs(z-w) <= 1 for z, w in zip(prev, h))
            assert all(abs(z-w) <= 1 for z, w in zip(prev[1:], h))
            if x < R:
                grid.append(pack(h))
            else:
                assert h == far
        prev = h
    grid += suffix
    assert len(grid) == H+1
    pair = []
    for side in (0, 1):
        t = grid.copy()
        if side:
            t[W] = pack(profile(a, i))
        if j is not None:
            face = W-1+side, j-(j <= a), int(j <= a), 1
        elif not side or i == 3*a:
            face = W-1+side, path[W-1+side]-1, 1, 1
        else:
            face = W, i, 0, 1
        assert inspect(t) == {face}
        pair.append(t)
    for x in range(H+1):
        change = 1 << (j or i) if x == W else 0
        assert all((c ^ b) & ~change == 0 for c, b in zip(pair[0][x], pair[1][x]))
    return pair


def test(a, mode, exhaustive, bg):
    H, W, F = 4*a, 2*a, 3*a
    x0 = W+4 if mode % 2 else F-3
    first = [(x, W) for x in range(W+2, F) if x != x0+1]
    if mode in (2, 3, 4):
        first += [(x0-1, y) for y in range(a+3, H, 6)]
    if mode == 5:
        first = [(x, 1+x % a) for x in range(W+2, F) if x not in (x0, x0+1)]
    if mode in (3, 4, 6):
        first += [(W, y) for y in range(a+1, F+1)]
    if mode in (1, 4):
        first += [(H-1, y) for y in range(a, F, 6)]
    if mode == 7:
        first += [(1+k, F-k) for k in range(W-1)]
    Random(313+mode).shuffle(first)
    X, y0 = window(a, first)
    B = X-1 if y0 is None else X-2
    assert len(first) <= H-2
    game = Paths(a)
    for x, y in first:
        if x <= B:
            game.read(x, y)
        elif x <= X and 0 < y < H:
            assert y0 is not None and a+2 < y
            game.read(W+1, y+(y <= y0))
    path = game.lock or game.path()
    far, suffix = common(a, path[-1], first, X, y0, B)
    spec = X, y0, B, far, suffix
    opts = [(j, path, j) for j in sorted(game.neg)]
    if not game.lock:
        old = game.block[W]
        ends = game.ends()
        for h in range(a+1, F+1):
            if ends >> h & 1:
                game.block[W] = old | (ends ^ (1 << h))
                opts.append((h, game.path(), None))
        game.block[W] = old
    assert len(opts) >= H-1-len(first)
    if not exhaustive:
        opts = opts[:1]+opts[len(opts)//2:len(opts)//2+1]+opts[-1:]
    prev = None
    for pivot, walk, j in opts:
        data = complete(a, first, walk, j, bg, spec)
        answers = [next(c for c in range(3) if data[0][x][c] >> y & 1) for x, y in first]
        assert (W, pivot) not in first
        assert prev is None or prev == answers
        prev = answers
    return len(opts), sum(x != W for x, y in first), y0 is not None


if __name__ == "__main__":
    cases = off = folded = scans = 0
    for a in (12, 288, 576):
        bg = list(blank(a))
        for mode in range(8):
            n, m, b = test(a, mode, a == 12, bg)
            cases += n
            off += m
            folded += b
            scans += 64*a*a*n
    print("pivots, off seam, shifted windows, triangle positions",
          cases, off, folded, scans)
