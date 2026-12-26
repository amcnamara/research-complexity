"""Finite checks for the two-layer obstruction under vertex permutations."""
from itertools import combinations
from math import comb
from random import Random

from graphs import edges, pair


def fixture(u, mode, rnd):
    b, w = (u+1)//2, u//2
    assert b+w == u
    universe = sorted(edges(range(u)))
    if mode == "scattered":
        rnd.shuffle(universe)
    if mode == "bipartite":
        universe.sort(key=lambda e: e[0] % 2 == e[1] % 2)
    if mode == "concentrated":
        universe.sort(key=lambda e: e[1])
    hidden = universe[:32*u]
    used = set()
    four = []
    for e in hidden:
        if not used.intersection(e):
            four.append(e)
            used.update(e)
            if len(four) == 4:
                break
    assert len(four) == 4
    heads = sorted(set(range(u))-used)[:2]
    used.update(heads)
    left = sorted(set(range(u))-used)
    residual = sum(not used.intersection(e) for e in hidden)
    assert residual >= 22*u
    for _ in range(100):
        rnd.shuffle(left)
        sizes = (b//2-3, b-b//2-1, w//2-3, w-w//2-3)
        assert min(sizes) >= 0 and sum(sizes) == len(left)
        cells = [{four[0][0], *heads}, {four[0][1]},
                 {x for x, _ in four[1:]}, {x for _, x in four[1:]}]
        pos = 0
        for cell, size in zip(cells, sizes):
            cell.update(left[pos:pos+size])
            pos += size
        a1, a2, b1, b2 = cells
        cuts = {pair(i, j) for x, y in [(a1, a2), (b1, b2)] for i in x for j in y}
        rem = [e for e in hidden if e in cuts and not used.intersection(e)]
        if len(rem) >= 2*u:
            break
    assert len(rem) >= 2*u
    first, second = a1 | a2, b1 | b2
    assert len(first) == b and len(second) == w
    extra = {pair(i, j) for i in heads for j in second}
    deletions = four + rem
    trim = sorted((edges(second) & cuts)-set(deletions[:u]))
    a0 = comb(b, 2)+comb(w, 2)
    d = 14
    rc = (u+15)//16
    beta = comb(b, 2)+comb(rc, 2)+1
    assert a0-d+1 > beta+d and a0 < 4*comb(u, 2)/5 and len(trim) >= d
    count = 0
    for i, j in combinations(range(d), 2):
        y = (edges(first) | edges(second)) - set(trim[:d-1-i])
        z = (y - set(deletions[:2*w-(j-i)])) | extra
        assert len(y) == a0-d+1+i and len(z) == a0-d+1+j
        assert edges(first) <= y
        assert all(pair(x, t) not in y for x in first for t in second)
        assert (y-z) <= set(hidden) and not z.intersection(four)
        assert all(edges(c) <= z for c in cells)
        assert all(pair(x, t) in z for x in heads for t in range(u) if x != t)
        assert all(pair(x, t) not in z for x in first-set(heads) for t in second)
        count += 1
    return count


if __name__ == "__main__":
    rnd = Random(2743)
    print("two-layer pairs", sum(fixture(u, mode, rnd)
          for u in (88, 89, 146, 147, 212, 213)
          for mode in ("scattered", "bipartite", "concentrated", "incident")))
