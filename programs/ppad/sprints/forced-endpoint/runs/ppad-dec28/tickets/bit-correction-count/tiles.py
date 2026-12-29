"""All physical faces, walls and signs for the finite alphabet in geometry.md."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]
base = run_path(str(ROOT / "bit-succinct-seam" / "routing.py"))
inlet = run_path(str(ROOT / "bit-two-ports" / "copies.py"))["first_square"]
ordinary = base["ordinary"]
crossing = base["crossing"]
step = base["STEP"]
zero = base["BLANK"]
T = 108
# Scale the two pinned templates in their own private run_path namespaces.
crossing.__globals__["S"] = T
inlet.__globals__["S"] = T
ring = ((1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1), (0, 0))


def stitch(t, parts):
    out = {}
    for a, b in product(range(3), repeat=2):
        for (x, y), label in parts.get((a, b), blank(t)).items():
            assert out.setdefault((t*a+x, t*b+y), label) == label
    return out


@cache
def blank(t):
    return ordinary(t, zero)


@cache
def terminal(side, sign):
    """Adapt the ring placement in bit-port-parity/literal.py."""
    last = 0 if sign == 1 else 6
    path = [ring[(2*side+i) % 8] for i in range((last-2*side) % 8+1)] + [(1, 1)]
    parts = {}
    for i, (x, y) in enumerate(path):
        state = [0]*4
        start = side if not i else step.index((path[i-1][0]-x, path[i-1][1]-y))
        state[start] = sign
        if i+1 < len(path):
            end = step.index((path[i+1][0]-x, path[i+1][1]-y))
            assert end != start
            state[end] = -sign
        parts[x, y] = ordinary(T//9, state)
    return stitch(T//9, parts)


def kind(state):
    weight = sum(map(abs, state))
    if weight == 0 or (weight == 2 and sum(state) == 0):
        return "ordinary"
    if weight == 4 and state[0] == -state[2] and state[1] == -state[3]:
        return "cross"
    return "ends"


def fill(state):
    if kind(state) == "ordinary":
        return ordinary(T, state)
    if kind(state) == "cross":
        return crossing(state)
    return stitch(T//3, {ring[2*d]: terminal(d, z) for d, z in enumerate(state) if z})


def audit(a):
    """Counts include southwest colour even for the upper triangle."""
    faces = Counter()
    for x, y in product(range(T), repeat=2):
        sw, se, ne, nw = a[x, y], a[x+1, y], a[x+1, y+1], a[x, y+1]
        for b, c in ((se, ne), (ne, nw)):
            if {sw, b, c} == {0, 1, 2}:
                faces[sw, 1 if (b-sw) % 3 == 1 else -1] += 1
    return faces


def rim(d):
    return [[(u, 0), (T, u), (u, T), (0, u)][d] for u in range(T+1)]


def wall(data, d):
    return tuple(data[x] for x in rim(d))


def target(d, z):
    expected = [2]*(T+1)
    if z:
        expected[T//2-1:T//2+1] = (0, 1) if (z == 1) == (d < 2) else (1, 0)
    return tuple(expected)


def check():
    counts = Counter()
    for state in product((-1, 0, 1), repeat=4):
        data = fill(state)
        for d, z in enumerate(state):
            assert wall(data, d) == target(d, z) == target((d+2) % 4, -z)
        want = Counter((0, z) for z in state if z and kind(state) == "ends")
        assert audit(data) == want
        counts[kind(state)] += 1

    entry = {(x, y): inlet(x, y) for x, y in product(range(T+1), repeat=2)}
    neighbor = {(x, y): 1 if x == 0 and y <= 2 else 2 for x, y in entry}
    assert not audit(entry) and not audit(neighbor)
    assert wall(entry, 0) == (2,)*(T-1)+(0, 1)
    assert wall(neighbor, 0) == (1,)+(2,)*T
    assert wall(entry, 1) == wall(neighbor, 3) == (1,)*3+(2,)*(T-2)
    assert wall(entry, 2) == target(0, 1)
    assert wall(entry, 3) == wall(neighbor, 1) == wall(neighbor, 2) == (2,)*(T+1)

    pair = blank(T).copy()
    pair[54, 54], pair[55, 55] = 0, 1
    assert audit(pair) == Counter({(0, -1): 1, (0, 1): 1})
    print(dict(counts), "inlet, neighbor, detached pair OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    check()
