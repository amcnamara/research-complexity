"""Check shared cells, inverse letters, identity steps and loop erasure in (8)."""
from itertools import product
from random import Random

from incidence import act, moves, points, trajectory, translate


def erase(route):
    keep = []
    for z in route:
        if z in keep:
            del keep[keep.index(z)+1:]
        else:
            keep.append(z)
    return keep


def segment(R, ell, u, move, x, y):
    r = R//ell
    if move:
        i, s, _ = move
        k = [a//r for a in act(u, move)]
        linear = ((i, s, 0),)
        first = act(x, linear[0])
    else:
        k = [0, 0]
        linear = ()
        first = x
    delta = [a-b+R*j for a, b, j in zip(y, first, k)]
    assert max(map(abs, delta)) <= 5*ell
    word = linear + translate(0, delta[0]) + translate(1, delta[1])
    route = list(trajectory(x, word, R))
    assert route[-1] == y
    return route


def validate(R, route):
    keep = erase(route)
    assert keep[0] == route[0] and keep[-1] == route[-1]
    assert len(keep) == len(set(keep))
    for x, y in zip(keep, keep[1:]):
        assert any(tuple(a % R for a in act(x, m)) == y for m in moves)
    assert (len(keep) == 1) == (route[0] == route[-1])


def cases(R, ell):
    r = R//ell
    cells = {u: tuple(tuple(R*i//r + a for i, a in zip(u, offset))
                      for offset in points(ell)) for u in points(r)}
    same = coincident = 0
    for u, row in cells.items():
        for move in (*moves, None):
            if move and tuple(a % r for a in act(u, move)) != u:
                continue
            for x, y in product(row, repeat=2):
                validate(R, segment(R, ell, u, move, x, y))
                same += 1
                coincident += int(x == y)
    rng = Random(2000*R + ell)
    loops = repeated = 0
    for _ in range(512):
        u = rng.choice(tuple(cells))
        x = rng.choice(cells[u])
        route = [x]
        labels = [u]
        for _ in range(17):
            move = rng.choice(moves)
            v = tuple(a % r for a in act(u, move))
            y = rng.choice(cells[v])
            route.extend(segment(R, ell, u, move, x, y)[1:])
            u, x = v, y
            labels.append(u)
        validate(R, route)
        loops += int(route[0] == route[-1])
        repeated += int(len(set(labels)) < len(labels))
    return same, coincident, 512, loops, repeated


if __name__ == "__main__":
    tests = [(3, 3), (5, 2), (7, 2), (11, 3), (17, 4), (31, 3)]
    print("same-cell pairs, coincident, long words, closed, repeating a cell")
    print(*map(sum, zip(*(cases(*pair) for pair in tests))))
