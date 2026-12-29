"""Probe path restoration and rows beyond the small joined replay."""
from itertools import permutations, product

from common import Family
from torus import frame, interaction, inv, mul, pairs, perm, propagate, reverse
from periphery import walk
from witness import fold


def identity_at_cyclic_cap():
    g = list(permutations(range(5)))
    middle = perm(5, (1, 2, 5), (3, 4))
    v = interaction()
    backward = reverse(v)
    for a, x in product(g, repeat=2):
        top = pairs(a, a, a) + [middle, x]
        for word in (v, backward):
            colors = top[:]
            paths = [perm(5)]*8
            wiring = list(range(8))
            for letter in word:
                i = abs(letter)-1
                u, o = (i, i+1) if letter > 0 else (i+1, i)
                y = colors[o] if letter > 0 else inv(colors[o])
                paths[wiring[u]] = mul(paths[wiring[u]], y)
                colors[u] = frame(colors[u], y)
                colors[u], colors[o] = colors[o], colors[u]
                wiring[u], wiring[o] = wiring[o], wiring[u]
            assert wiring == list(range(8))
            assert colors == top and paths == [perm(5)]*8
    print("cyclic cap inputs per direction:", len(g)**2, flush=True)


def restored():
    f = Family(12, budget=3, subset=[(3, 2), (4, 3), (7, 6), (8, 4), (9, 3), (11, 10)])
    w = f.braid()
    for key in f.rows:
        r, j = key
        for mask, half in [(0, j), (5, j+r)]:
            v = f.initial(key, mask, 12)
            u = propagate(v, w)
            assert u == f.expected(key, mask, 12)
            out = walk(u, fold(f.n, w, 2*half), (f.seam, half))
            assert out and out[0] == perm(12) and out[2] == -1-2*half
        print("normalized pairs, longitude, writhe:", key, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    identity_at_cyclic_cap()
    restored()
