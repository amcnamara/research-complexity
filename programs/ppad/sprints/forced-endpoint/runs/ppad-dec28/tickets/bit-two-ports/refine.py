"""Finite tests of the converse, including a cell-level two-port inlet.
Run with python3 -B refine.py. The coarse router is from the pinned sibling.
"""

from collections import Counter
from functools import cache
from itertools import permutations, product

from copies import DELTA, INLET, S, first_square, tiles


A, B, C, D = range(4)  # bottom, right, top, left
sides = tiles["sides"]
blank = tiles["BLANK"]
entry, neighbor = "inlet", "neighbor"


def refine(state, right):
    small = {}
    if state == entry:
        return {(2, 0): entry, (2, 1): sides(A, D),
                (1, 1): sides(B, C), (1, 2): sides(A, C)}
    if state == neighbor:
        return {(0, 0): neighbor}
    if sum(bool(j) for j in state) == 1:
        assert state[C] and not state[A] and not state[B] and not state[D]
        # Follow the incoming pattern to a west (right) or south (left)
        # terminal. Reverse the whole pattern at a nonzero source.
        path = {(1, 2): sides(C, A), (1, 1): sides(C, B)}
        if right:
            path[2, 1] = sides(D)
        else:
            path[2, 1] = sides(D, C)
            path[2, 2] = sides(A)
        return {pos: tuple(state[C]*k for k in kind) for pos, kind in path.items()}
    if all(state):
        for i, sign in enumerate(state):
            if sign != 1:
                continue
            j, = (j for j in ((i+1) % 4, (i+3) % 4) if state[j] == -1)
            dx, dy = DELTA[i]
            ex, ey = DELTA[j]
            small[1+dx, 1+dy] = sides(i, j)
            small[1+dx+ex, 1+dy+ey] = sides((j+2) % 4, (i+2) % 4)
            small[1+ex, 1+ey] = sides(i, j)
        assert len(small) == 6
        return small
    small[1, 1] = state
    for i, sign in enumerate(state):
        if sign:
            dx, dy = DELTA[i]
            j = (i+2) % 4
            small[1+dx, 1+dy] = sides(i, j) if sign == 1 else sides(j, i)
    return small


@cache
def inspect(kind):
    if kind == entry:
        labels = {(x, y): first_square(x, y) for x, y in product(range(S+1), repeat=2)}
        expected = {INLET: 1, 2*S+S//2: -1}
    elif kind == neighbor:
        labels = {(x, y): 1 if x == 0 and y <= 2 else 2
                  for x, y in product(range(S+1), repeat=2)}
        expected = {}
    else:
        labels = tiles["ordinary"](S, kind)
        expected = {i*S+S//2-int(i < 2): v for i, v in enumerate(kind) if v}

    faces, ports = tiles["inspect"](labels)
    assert dict(ports) == expected and len(ports) <= 2
    assert faces == ((sum(expected.values()),) if len(ports) == 1 else ())
    walls = tuple(tuple(labels[x, y] for x, y in pts) for pts in (
        [(x, 0) for x in range(S+1)], [(S, y) for y in range(S+1)],
        [(x, S) for x in range(S+1)], [(0, y) for y in range(S+1)]))
    literal = None
    if faces:
        # Read the actual southwestern label of the fully coloured cell.
        full = []
        for x, y in product(range(S), repeat=2):
            a, b = labels[x, y], labels[x+1, y]
            c, d = labels[x+1, y+1], labels[x, y+1]
            for z in ((a, b, c), (a, c, d)):
                if len(set(z)) == 3:
                    full.append(a)
        literal, = full
    return faces, ports, walls, literal


empty = (2,)*(S+1)


@cache
def outside(kind, side):
    wall = inspect(kind)[2][side]
    if side == A and kind == entry:
        assert wall == (2,)*(S-1)+(0, 1)
    elif side == A and kind == neighbor:
        assert wall == (1,)+(2,)*S
    else:
        assert wall == empty


@cache
def shared(kind, other, side):
    assert inspect(kind)[2][side] == inspect(other)[2][(side+2) % 4]


def check_layout(succ, colors):
    n = len(colors)
    t = 2*n+2
    pred = {v: u for u, v in succ.items()}
    expected = Counter()
    for v in range(1, n):
        sign = int(v in pred)-int(v in succ)
        if sign:
            x = 2*v+int(sign < 0)+(colors[v] ^ (sign < 0))*(t+2)
            expected[3*x+2, 1 if x >= t else 2, sign] += 1

    layout, crossings = {}, 0
    for i, j in product(range(2*t), range(t)):
        if (i, j) == (t-1, 0):
            spec = entry
        elif (i, j) == (t, 0):
            spec = neighbor
        else:
            spec = tiles["local_state"](i, j, succ, pred, colors)
            crossings += int(all(spec))
        for (a, b), kind in refine(spec, i >= t).items():
            layout[3*i+a, 3*j+b] = kind

    found, totals = Counter(), Counter()
    for i, j in product(range(6*t), range(3*t)):
        kind = layout.get((i, j), blank)
        faces, ports, _, literal = inspect(kind)
        for side, (dx, dy) in enumerate(DELTA):
            x, y = i+dx, j+dy
            if 0 <= x < 6*t and 0 <= y < 3*t:
                shared(kind, layout.get((x, y), blank), side)
            else:
                outside(kind, side)
        totals[len(ports)] += 1
        for sign in faces:
            found[i, j, sign] += 1
            right = i >= 3*t
            vertex = (i//3-int(right)*(t+2))//2
            assert literal == colors[vertex] == (right ^ (sign < 0))
            totals["literal"] += 1
    assert found == expected and sum(s for _, _, s in found) == 1
    votes = {(i >= 3*t) ^ (s < 0) for i, j, s in found}
    common = len(votes) == 1
    if common:
        d = sum(s for x, _, s in found if x >= 3*t)
        assert votes == {d > 0}
        for half in (False, True):
            assert len({s for x, _, s in found if (x >= 3*t) == half}) <= 1
    return Counter(layouts=1, common=int(common), answers=sum(found.values()),
                   crossings=crossings, literal=totals['literal'], empty=totals[0], single=totals[1], double=totals[2])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    kinds = [blank, entry, neighbor] + [sides(i) for i in range(4)]
    kinds += [sides(None, i) for i in range(4)]
    kinds += [sides(i, j) for i, j in permutations(range(4), 2)]
    for kind in kinds:
        inspect(kind)
    stats = Counter()
    for graph in tiles["possibilities"]():
        for tail in product((0, 1), repeat=3):
            stats.update(check_layout(graph, (0,)+tail))
    print(len(kinds), "fine tile states", dict(stats))
