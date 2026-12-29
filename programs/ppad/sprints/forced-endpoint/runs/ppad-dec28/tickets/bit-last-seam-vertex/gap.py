"""Common continuation of the collar profiles. Absolute coordinates for the reader."""
from collar import Paths, blank, left, shift, profile, taper, inspect


def pack(row):
    out = [0]*3
    for y, v in enumerate(row):
        out[(v+2) % 3] |= 1 << y
    return out


def suffix(a):
    H = 4*a
    top = list(profile(a, 3*a, 1))
    return [max(-min(y, H-y, a-4), max(top[y:y+7])-6) for y in range(H+1)]


def join(a, X, word, far):
    H = 4*a
    for t in range(7):
        col = [max(-min(y, H-y, H-X-t),
                   max(word[y:y+t+1])-t,
                   max(far[max(0, y+t-6):y+1])-(6-t))
               for y in range(H+1)]
        assert t or col == word
        assert t != 6 or col == far
        assert col[0] == col[-1] == 0
        if t not in (0, 6):
            yield pack(col)


def game(a, mode):
    W, F, H = 2*a, 3*a, 4*a
    far = suffix(a)
    code = list(taper(a, far))
    t = Paths(a)
    if mode < 3:
        lo = hi = [W+1, F-2, W+a//2][mode]
        budget = 0
    else:
        lo, hi = W+1, F-2
        budget = ((a+2)//5).bit_length()-1
    keep = set(range(lo, hi+1))
    log = []
    cuts = ties = 0
    changes = {y for y, (b, v) in enumerate(zip(profile(a), far)) if (b-v) % 3}
    assert all(a-6 <= y <= a+1 or F-6 <= y <= F+1 or H-6 <= y for y in changes)
    pos = list(range(a+1, F+1))
    neg = sorted(t.neg)
    probes = 0
    for k in range(H-2):
        if mode < 3:
            if k % 3 == 2:
                x, y = hi+6, 2+k
            elif mode == 1:
                x, y = lo, 1+k
            else:
                x, y = W-1, 1+k
        elif mode >= 7:
            stop = ((a+2)//(10 if mode == 8 else 5))-1
            if k == 0 and mode == 8:
                x, y = (W+F+5)//2, F-2
            elif k < stop:
                x, y = min(keep)+5, W
            elif k < W-1 + stop:
                x, y = W, pos[k-stop]
            else:
                x, y = W+1, neg[k-W+1-stop]
        elif mode in (3, 4):
            if k < budget:
                # Aim at a middle gap, trying to lose half the candidates.
                x, y = (lo+hi+6)//2, (F-2 if mode == 3 else 2*a+k)
            else:
                x, y = (W+1, pos[k-budget]) if k < W+budget else (
                    F+4 if k % 2 else W, neg[k-W-budget])
        elif mode == 5:
            if k < W:
                x, y = W+1, pos[-k-1]
            elif k < W+budget:
                x, y = (lo+hi+6)//2, F
            else:
                x, y = W, neg[k-W-budget]
        else:
            if k < W-1:
                x, y = W-1, a+2+k
            elif k < W-1+budget:
                x, y = (lo+hi+6)//2, F
            else:
                x, y = H-1, 1+k
        if W+2 <= x <= F+3:
            probes += 1
        if mode < 3 or x <= W+1 or x > F+3:
            if x <= min(keep):
                c = t.read(x, y)
            else:
                assert x >= max(keep)+6
                c = (2+min(H-x, max(x-H, far[y]))) % 3
        else:
            proxy = t.read(W, y)
            outer = (2+far[y]) % 3
            near = {r for r in keep if r >= x}
            other = {r for r in keep if r <= x-6}
            if proxy == outer:
                ties += 1
                keep = near | other
                c = proxy
            else:
                cuts += 1
                if len(near) >= len(other):
                    keep, c = near, proxy
                else:
                    keep, c = other, outer
            assert (a+2) >= 5*(2**cuts)*(ties+1)
        lo, hi = min(keep), max(keep)
        log.append((x, y, c))
    if 3 <= mode < 7:
        assert probes == budget
    if mode == 7:
        assert ties == (a+2)//5-1 and not cuts
    X = lo
    path = t.lock or t.path()
    i = path[-1]
    j = min(t.neg) if t.lock else None
    word = list(profile(a, i, j)) if t.lock else list(profile(a))
    return t, X, path, j, log, word, far, code


def verify(a, bg, result):
    W = 2*a
    t, X, path, j, log, word, far, code = result
    i = path[-1]
    grid = [c.copy() for c in bg] + [pack(word)]*(X-W+1)
    for x in range(1, W):
        y = path[x]
        c = left(a, x, y)
        grid[x][c] ^= 1 << y
        grid[x][(c-shift(a, x, y)) % 3] |= 1 << y
    grid.extend(join(a, X, word, far))
    grid.extend(code[X+6-W:])
    assert len(grid) == 4*a+1
    for side in (0, 1):
        if side:
            grid[W] = pack(profile(a, i))
        if j is not None:
            f = (W-1+side, j-1, 1, 1) if j <= a else (W-1+side, j, 0, 1)
        elif not side or i == 3*a:
            f = (W-1+side, path[W-1+side]-1, 1, 1)
        else:
            f = (W, i, 0, 1)
        for x, y, c in log:
            assert grid[x][c] >> y & 1
        assert inspect(grid) == {f}


if __name__ == "__main__":
    count = turns = off = far_reads = visits = 0
    for a in (288, 576):
        bg = list(blank(a))
        for mode in range(9):
            result = game(a, mode)
            verify(a, bg, result)
            t, X, _, _, log = result[:5]
            turns += t.lock is not None
            off += sum(x != 2*a for x, y, c in log)
            far_reads += sum(x > X for x, y, c in log)
            count += 2
            visits += 64*a*a
    print("turns, grids, triangle positions, off seam, beyond gap",
          turns, count, visits, off, far_reads)
