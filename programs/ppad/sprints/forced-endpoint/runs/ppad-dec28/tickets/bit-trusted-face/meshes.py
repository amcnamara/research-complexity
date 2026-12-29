"""Small synthetic grids only. Check observable signatures against actual triangles."""
from collections import defaultdict
from functools import cache
from itertools import product
from patterns import tile, radius, vertices
from tiles import sign
from uniform import B, R, T, L, MID, TYPES


def graphs(size):
    # All possible source-valid partial injections, loops deleted.
    for arcs in product(range(size), repeat=size):
        live = [z for i, z in enumerate(arcs) if z and i != z]
        if arcs[0] and len(live) == len(set(live)) == sum(z != 0 for z in arcs):
            yield arcs


def board(arcs, center):
    size = len(arcs)
    off = 24*size
    ports = defaultdict(lambda: [0]*4)
    ports[0, 0][0] = 1
    for i, z in enumerate(arcs):
        if not z:
            continue
        step = 1 if z > i else -1
        for j in range(i, z, step):
            r = 1 if step == 1 else 3
            ports[j, i][r] = -1
            ports[j+step, i][(r+2) % 4] = 1
            t = 2 if step == 1 else 0
            ports[z, j][t] = -1
            ports[z, j+step][(t+2) % 4] = 1
    out = {(x, 0): (1 if x <= off+7 else 2) for x in range(64*size+1)}
    for (i, j), word in ports.items():
        for (x, y), c in tile(tuple(word), center).items():
            pt = (off+16*i+x, 1+16*j+y)
            assert out.setdefault(pt, c) == c
    return {p: v for p, v in out.items() if v}


def legal(x, y, o, bound):
    return min(x, y) >= 0 and x+y+1+o <= bound


def actual(d, x, y, o):
    return sign(*(d.get(p, 0) for p in vertices((x, y, o))))


@cache
def ring(t, near, o):
    hi = t+int(near)
    ps = ([(i, -t) for i in range(-t, hi)] + [(hi, i) for i in range(-t, hi)]
          + [(i, hi) for i in range(hi, -t, -1)] + [(-t, i) for i in range(hi, -t, -1)])
    if near:
        ps.remove((-t, -t) if o else (hi, hi))
    assert all(radius(p, (0, 0, o), near) == t for p in ps)
    return ps


def observed(d, bound, u, x, y, t, near):
    o = u[2]

    def read(a, b):
        assert radius((a, b), (0, 0, o), near) == t
        assert (a, b) not in vertices((0, 0, o))
        if x+a < 0 or y+b < 0 or x+a+y+b > bound:
            return 3
        return d.get((x+a, y+b), 0)

    def mid_previous(delta):
        pair = (read(delta-1, delta-1), read(delta-1, delta))
        return {(1, 0): 1, (2, 0): -1}.get(pair, 0)

    if u == MID and t == 1 and not near:
        return mid_previous(0)
    ls = [read(*p) for p in ring(t, near, o)]
    if 3 in ls:
        return 0
    wind = sum((a, b) == (1, 2) for a, b in zip(ls, ls[1:]+ls[:1])) - sum(
        (a, b) == (2, 1) for a, b in zip(ls, ls[1:]+ls[:1]))
    if u == MID:
        if t == 16:
            for delta in ([-16, 16] if near else [-16]):
                wind -= sign(read(delta, delta), read(delta+1, delta), read(delta, delta+1))
        if t == 17:
            wind -= mid_previous(-16)
            wind -= {0: 0, 1: -1, 2: 1}[read(17, 14)]
        return wind
    if t == 9:
        if u == B and (read(-9, -9), read(-7, -9)) == (0, 2):
            wind += 1
        if u == L and (read(-9, -9), read(-9, -7)) == (0, 2):
            wind -= 1
    return wind if wind == (1 if u in (B, T) else -1) else 0


def check(arcs, center):
    size = len(arcs)
    bound, off = 64*size, 24*size
    d = board(arcs, center)
    # Every full cell touches at least one nonzero point.
    candidates = {(i-a, j-b, o) for i, j in d for a, b, o in product(range(2), repeat=3)
                  if legal(i-a, j-b, o, bound)}
    hits = {p: actual(d, *p) for p in candidates if actual(d, *p)}
    assert sum(hits.values()) == 1
    trials = yes = 0
    for u in ([MID] if center else TYPES):
        a, b, o = u
        for x in range((off+a) % 16, bound, 16):
            y0 = (x-off-a+b+1) % 64
            for y in range(y0, bound-x-o, 64):
                expect = hits.pop((x, y, o), 0)
                for near in (False, True):
                    for t in range(1 if near or center else 2, (18 if center else 10)-near):
                        got = observed(d, bound, u, x, y, t, near)
                        assert got == expect, (arcs, center, u, x, y, t, near, got, expect)
                        trials += 1
                        yes += int(bool(expect))
    assert not hits
    return trials, yes


if __name__ == '__main__':
    for size in (2, 4, 8):
        examples = list(graphs(size)) if size < 8 else [
            (6, 4, 0, 7, 0, 2, 0, 0), (1, 0, 4, 5, 2, 6, 7, 3),
            (7, 3, 4, 0, 0, 1, 2, 0), (5, 6, 7, 1, 3, 0, 0, 0)]
        runs = [check(a, c) for a in examples for c in [False, True]]
        trials, yes = map(sum, zip(*runs))
        print('vertices', size, 'graphs', len(examples), 'grid/shell tests', trials,
              'yes', yes, 'no', trials-yes)
