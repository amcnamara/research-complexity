"""Check the fixed frame, the rotation and both parity cases of the inner game."""
from itertools import product
from batch import test, pack
from collar import blank, taper, profile, shift
from cone import inspect
from corners import cost, rim


def anchors(H):
    W, T = H//2, H-6
    out = {}
    for x, y in rim(H):
        if x == 0:
            z = int(y <= 3)
        elif y == H or (x == H and y > W):
            z = -1
        else:
            z = 2
        out[x, y] = z
    for x, y in rim(H-12):
        x, y = 6+x, 6+y
        out[x, y] = (2 if x < T else 3 if y <= W else int(y >= T-3))
    out[W, W], out[W+1, W], out[W, W+1] = 0, 1, -1
    return out


def frame(H):
    # Evaluate the canonical formula directly on a control square.
    a = anchors(H)
    f = {(H//2, H//2, 0): 1}
    ext = [[0]*3 for _ in range(H+1)]
    for x, y in product(range(H+1), repeat=2):
        if min(x, y, H-x, H-y) > 6 and (x, y) not in a:
            continue
        v = x, y
        h = min(k+cost(u, v, f) for u, k in a.items())
        if v in a:
            assert a[v] == h
        if min(x, y, H-x, H-y) <= 6:
            ext[x][h % 3] |= 1 << y
    return ext


def install(ext, data):
    H, L = len(ext)-1, len(data)-1
    assert H == L+12
    cols = [c.copy() for c in ext]
    for x, words in enumerate(data):
        k = H-6-x
        for i, b in enumerate(words):
            r = int(format(b, '0%db' % (L+1))[::-1], 2) << 6
            assert cols[k][i] & r == cols[k][i] & (((1 << (L+1))-1) << 6)
            cols[k][i] |= r
        assert sum(c.bit_count() for c in cols[k]) == H+1
    return cols


def tiny(H):
    g = frame(H)
    a = (H-12)//4
    W, F = 2*a, 3*a
    base = list(blank(a))
    for t in range(W):
        cols = [c.copy() for c in base]
        for x in range(1, W):
            y = F-min(t, x-1)
            k = next(i for i in range(3) if (cols[x][i] >> y) & 1)
            cols[x][k] ^= 1 << y
            cols[x][(k-shift(a, x, y)) % 3] |= 1 << y
        hits = []
        for i in (None, F-t):
            inner = cols+[pack(list(profile(a, i)))]
            inner += list(taper(a, list(profile(a))))[1:]
            full = inspect(inner)
            assert len(full) == 1
            x, y, k, s = full.pop()
            assert s == 1
            outer = install(g, inner)
            assert inspect(outer) == {(H-7-x, H-7-y, 1-k, 1)}
            hits.append(outer)
        assert sum((b ^ c).bit_count() for l, r in zip(*hits)
                   for b, c in zip(l, r)) == 2
    return W


if __name__ == "__main__":
    count = sum(tiny(H) for H in (64, 72))
    print("control pairs", count)
    p = 0
    for a in (288, 576):
        for x in range(2*a+2, 3*a):
            assert 0 < 4*a-6-x < 2*(a-3)
        for y in range(1, a+3):
            assert 4*a-6-y > 3*(a-3)
        bg = list(blank(a-3))
        for mode in range(8):
            n, _, _ = test(a-3, mode, False, bg)
            p += n
    print("inner pivot pairs", p)
