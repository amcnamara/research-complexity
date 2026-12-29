"""Check full faces, reflected ports, shifts and answer alphabets on small boards."""

from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product
from subprocess import check_output
from types import ModuleType

from inspection import tables

PIN = "c0b6412568df691ae070706fa38f1510439fa803"
PATH = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py"
tile = ModuleType("routing")
exec(compile(check_output(["git", "show", PIN+":"+PATH]), PATH, "exec"), tile.__dict__)

S, R, J = 36, 512, 4
t = 2*R*J
W = S*t
m, a, k = 2, 1, 2
L, P = a*m, m**k
blocks = tuple(product(permutations(range(m)), repeat=a*k))
shifts = list(product(range(P), repeat=2))
blank = tile.BLANK
south, east, north, west = range(4)


def words(left, right):
    return tuple(2*x+y for x, y in tables(m, a, k, left, right))


@cache
def image(state):
    if state == "pair":
        patch = tile.ordinary(S, blank)
        patch[16, 16], patch[17, 17] = 0, 1
        return patch
    if state in ("in0", "in1"):
        inlet = tile.rectangle(2*S, S, {(S-1, 0): 1, (S//2, S): -1})
        return {(x, y): inlet[x+(state == "in1")*S, y]
                for x, y in product(range(S+1), repeat=2)}
    return tile.ordinary(S, state)


@cache
def facts(state):
    picture = image(state)
    signs = []
    for i, j in product(range(S), repeat=2):
        q, r, s, z = (picture[i, j], picture[i+1, j],
                      picture[i+1, j+1], picture[i, j+1])
        for flag, labels in enumerate(((q, r, s), (q, s, z))):
            if len(set(labels)) == 3:
                sign = 1 if (labels[1]-q) % 3 == 1 else -1
                signs.append((i, j, flag, sign))
    rims = tuple(tuple(picture[pt] for pt in side) for side in (
        [(x, 0) for x in range(S+1)], [(S, y) for y in range(S+1)],
        [(x, S) for x in range(S+1)], [(0, y) for y in range(S+1)]))
    if state == "pair":
        assert sorted(r[-1] for r in signs) == [-1, 1]
    elif isinstance(state, tuple):
        assert [r[-1] for r in signs] == ([sum(state)] if sum(state) else [])
        for d, line in enumerate(rims):
            v = state[d] * (1 if d in (south, east) else -1)
            assert line == (2,)*17 + {0: (2, 2), 1: (0, 1), -1: (1, 0)}[v] + (2,)*18
    else:
        assert not signs
    return signs, rims


def path(grid, points, inlet=False):
    # Join individual boxes without the permutation circuit.
    line = [points[0]]
    for (x, y), (xx, yy) in zip(points, points[1:]):
        dist = abs(xx-x)+abs(yy-y)
        assert dist and (x == xx or y == yy)
        line.extend((x+i*((xx-x)//dist), y+i*((yy-y)//dist)) for i in range(1, dist+1))
    for i, p in enumerate(line):
        def direction(q):
            return tile.STEP.index((q[0]-p[0], q[1]-p[1]))
        arrive = direction(line[i-1]) if i else (south if inlet else None)
        leave = direction(line[i+1]) if i+1 < len(line) else None
        assert p not in grid
        grid[p] = tile.sides(arrive, leave)


def board(b, u, z, f):
    v, d = u ^ z, 4+u
    cells = {(-1, 0): "in0", (0, 0): "in1", (2, 0): "pair"}
    path(cells, [(-1, 1), (-1, 2+v), (d if b else -d, 2+v)], True)
    for repeat in range(J//L):
        for i, val in enumerate(f):
            y = repeat*2*R*L + R//4 + 8*(i*P+(val ^ v))
            points = [(-d, y), (-1, y), (-1, y+1), (d, y+1)]
            path(cells, points if b else points[::-1])
    return cells


def inspect(b, cells):
    full, charges = [], {}
    for (x, y), state in cells.items():
        assert -t+1 <= x < t-1 and 0 <= y < t-1
        signs, rims = facts(state)
        for direction, (dx, dy) in enumerate(tile.STEP):
            if y == 0 and direction == south:
                ext = tuple({-1: 0, 0: 1}.get(x*S+j, 2) for j in range(S+1))
                assert rims[direction] == ext
            else:
                nbr = cells.get((x+dx, y+dy), blank)
                assert rims[direction] == facts(nbr)[1][(direction+2) % 4]
        charge = sum(item[-1] for item in signs)
        if charge:
            charges[x, y] = charge
            assert ((x >= 0) ^ (charge < 0)) == b
        full.extend((x, y, *item) for item in signs)
    assert len(full) == 2*J+3
    assert sum(((x >= 0) ^ (s < 0)) == b for x, y, i, j, h, s in full) == 2*J+2
    assert sum(charges.values()) == 1 and len(charges) == 2*J+1
    for x, y, *_ in full:
        assert any((x >= 0) == (xx >= 0) and max(abs(x-xx), abs(y-yy)) <= R
                   for xx, yy in charges)
    return charges, full


@cache
def alphabets(states):
    triples = 0
    for p in product(range(S+1), repeat=2):
        outputs = [image(s)[p] for s in states]
        if len(set(outputs)) == 3:
            triples += 1
            vs = defaultdict(set)
            for label, (u, z) in zip(outputs, shifts):
                vs[label].add(u ^ z)
            assert min(map(len, vs.values())) == 1
            for v in range(P):
                assert sum(v in s for s in vs.values()) <= 2
    return triples


def label(cells, X, Y):
    if X in (0, 2*W) or Y in (0, W):
        return {(W-1, 0): 0, (W, 0): 1}.get((X, Y), 2)
    x, i = divmod(X, S)
    y, j = divmod(Y, S)
    return image(cells.get((x-t, y), blank))[i, j]


def main():
    tile.tile_check()
    assert L*P <= R//64 and J % L == 0
    variants = {words(x, y) for x, y in product(blocks, repeat=2)}
    total = supplied = triples = 0
    for b in range(2):
        for f in variants:
            group, all_hits = [], Counter()
            for u, z in shifts:
                cells = board(b, u, z, f)
                charges, full = inspect(b, cells)
                group.append(cells)
                all_hits.update(charges.keys())
                supplied += len(full)
                total += 1
            assert set(all_hits.values()) == {1}
            for pt in set().union(*group):
                triples += alphabets(tuple(c.get(pt, blank) for c in group))
        for u, z in shifts:
            # Even the sets of occupied terminal positions are injective.
            patterns = [frozenset(inspect(b, board(b, u, z, f))[0]) for f in variants]
            assert len(set(patterns)) == len(variants)
    print(total, "boards,", supplied, "allowed supplies,", triples,
          "three-valued local vertices across shift classes")


if __name__ == "__main__":
    main()
