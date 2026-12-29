"""Local tile, routing and abstract incidence checks for boxes.md.

Directions bottom, right, top, left are in counterclockwise perimeter order.
An incoming port has sign +1. Absent ports have sign zero.
"""

from collections import Counter
from functools import cache
from itertools import permutations, product


SOUTH, EAST, NORTH, WEST = range(4)
STEP = ((0, -1), (1, 0), (0, 1), (-1, 0))
S = 36
BLANK = (0, 0, 0, 0)


def sides(enter=None, leave=None):
    return tuple(int(i == enter)-int(i == leave) for i in range(4))


def rim(x, y, w, h):
    return ([(x+j, y) for j in range(w)] + [(x+w, y+j) for j in range(h)]
            + [(x+w-j, y+h) for j in range(w)] + [(x, y+h-j) for j in range(h)])


def rectangle(w, h, ports):
    """ports maps a starting perimeter vertex to an incoming/outgoing sign."""
    border = rim(0, 0, w, h)
    labels = dict.fromkeys(border, 2)
    for p, v in ports.items():
        q = border[(border.index(p)+1) % len(border)]
        assert labels[p] == labels[q] == 2
        labels[p], labels[q] = (0, 1) if v == 1 else (1, 0)
    if len(ports) == 2:
        assert sum(ports.values()) == 0
        carried = {}
        last = 0
        for p in border*2:
            if labels[p] != 2:
                last = labels[p]
            carried[p] = last
        for x, y in product(range(1, w), range(1, h)):
            proj = {carried[p] for dx, dy in STEP if (p := (x+dx, y+dy)) in carried}
            assert len(proj) <= 1
            labels[x, y] = next(iter(proj), 0)
    return {p: labels.get(p, 2) for p in product(range(w+1), range(h+1))}


def ordinary(length, state):
    a, b = length//2-1, length//2
    starts = [(a, 0), (length, a), (b, length), (0, b)]
    return rectangle(length, length, {p: v for p, v in zip(starts, state) if v})


def crossing(state):
    """Each of two adjacent incoming sides turns toward the adjacent exit."""
    small = {}
    for i in range(4):
        if state[i] != 1:
            continue
        j, = (x for x in ((i-1) % 4, (i+1) % 4) if state[x] == -1)
        dx, dy = STEP[i]
        ex, ey = STEP[j]
        small[1+dx, 1+dy] = sides(i, j)
        small[1+dx+ex, 1+dy+ey] = sides((j+2) % 4, (i+2) % 4)
        small[1+ex, 1+ey] = sides(i, j)
    assert len(small) == 6
    whole = {}
    for i, j in product(range(3), repeat=2):
        sub = ordinary(S//3, small.get((i, j), BLANK))
        for (x, y), label in sub.items():
            pt = (x+i*(S//3), y+j*(S//3))
            assert whole.setdefault(pt, label) == label
    return whole


def inspect(labels, x0=0):
    """Check all physical triangles, and compute the full signed boundary."""
    def sg(a, b, c):
        return int((b-a) % 3 == 1)*2-1 if len({a, b, c}) == 3 else 0
    found = []
    for i, j in product(range(S), repeat=2):
        x = x0+i
        a, b = labels[x, j], labels[x+1, j]
        c, d = labels[x+1, j+1], labels[x, j+1]
        found.extend(v for v in (sg(a, b, c), sg(a, c, d)) if v)
    border = rim(x0, 0, S, S)
    flux = {}
    for k, (p, q) in enumerate(zip(border, border[1:]+border[:1])):
        if {labels[p], labels[q]} == {0, 1}:
            flux[k] = 1 if labels[p] == 0 else -1
    assert sum(found) == sum(flux.values())
    return tuple(found), tuple(flux.items())


@cache
def tile(state):
    labels = crossing(state) if all(state) else ordinary(S, state)
    full, flux = inspect(labels)
    assert full == ((sum(state),) if sum(state) else ())
    assert dict(flux) == {i*S+S//2-int(i < 2): v for i, v in enumerate(state) if v}
    return full, flux


def tile_check():
    states = [BLANK] + [sides(d) for d in range(4)] + [sides(None, d) for d in range(4)]
    states += [sides(a, b) for a, b in permutations(range(4), 2)]
    states += [(a, b, -a, -b) for a, b in product((-1, 1), repeat=2)]
    for state in states:
        tile(state)
    wide = rectangle(2*S, S, {(S-1, 0): 1, (S//2, S): -1})
    halves = [inspect(wide, x) for x in (0, S)]
    assert all(not faces for faces, _ in halves)
    assert len(states) == 25
    return [flux for _, flux in halves]


def local_state(x, y, succ, pred, labels):
    """Decode a single box using a constant number of incidence lookups."""
    n = len(labels)
    t = 2*n+2

    def column(v, out):
        if v == 0:
            assert out
            return t-1
        side = labels[v] ^ (v in succ and v not in pred)
        return 2*v+int(out)+side*(t+2)

    if x == t-1:
        node = (0, True)
    elif x < 2*n or x >= t+2:
        off = x if x < 2*n else x-t-2
        v, out = off//2, bool(off % 2)
        node = (v, out) if v and column(v, out) == x else None
    else:
        node = None

    state = [0]*4
    if node is not None:
        v, out = node
        live = (v in succ) if out else (v in pred)
        if y == 0:
            assert v
            if live:
                state[NORTH] = -1 if out else 1
                if v in succ and v in pred:
                    state[WEST if out else EAST] = 1 if out else -1
        elif live:
            top = (v if out else pred[v])+1
            if y <= top:
                state[SOUTH] = 1 if out else -1
            if y < top:
                state[NORTH] = -state[SOUTH]
    if y-1 in succ:
        a, b = column(y-1, True), column(succ[y-1], False)
        u, z = sorted((a, b))
        direction = 1 if a < b else -1
        if u < x <= z:
            state[WEST] = direction
        if u <= x < z:
            state[EAST] = -direction
    return tuple(state)


def verify(succ, labels, halves, insert=False):
    n = len(labels)
    t = 2*n+2
    pred = {v: u for u, v in succ.items()}
    expected = Counter()
    for v in range(1, n):
        degree = int(v in pred)-int(v in succ)
        if degree:
            side = labels[v] ^ (degree < 0)
            x = side*(t+2)+2*v+int(degree < 0)
            expected[x, 0, degree] += 1

    faces, ports, crossings = Counter(), {}, 0
    nxt, prev = {}, {}
    source = (-1, -1, -1)

    def arc(a, b):
        assert a not in nxt and b not in prev
        nxt[a], prev[b] = b, a

    for x, y in product(range(2*t), range(t)):
        if not y and x in (t-1, t):
            flux = halves[x-t+1]
        else:
            state = local_state(x, y, succ, pred, labels)
            crossings += int(all(state))
            full, flux = tile(state)
            if insert and (x, y) == (t+2, 0):
                assert state == BLANK and not full and not flux
                body = ordinary(S, BLANK)
                body[16, 16], body[17, 17] = 0, 1
                assert inspect(body) == ((-1, 1), ())
            for sg in full:
                faces[x, y, sg] += 1
        incoming, outgoing = [], []
        for k, sg in flux:
            port = (x, y, k)
            ports[port] = sg
            (incoming if sg == 1 else outgoing).append(port)
        for a, b in zip(incoming, outgoing):
            arc(a, b)
    assert faces == expected and sum(sg for _, _, sg in faces) == 1
    # Across boxes the two counterclockwise traversals run in reverse order.
    for (x, y, k), sg in ports.items():
        i, j = divmod(k, S)
        dx, dy = STEP[i]
        other = (x+dx, y+dy, (i+2) % 4*S+S-1-j)
        if (x, y, k) == (t-1, 0, S-1):
            assert sg == 1
            arc(source, (x, y, k))
        else:
            assert ports[other] == -sg
            if sg == -1:
                arc((x, y, k), other)
    assert set(ports) | {source} == nxt.keys() | prev.keys()
    assert source in nxt and source not in prev
    ends = (nxt.keys() ^ prev.keys())-{source}
    assert Counter((x, y, ports[x, y, k]) for x, y, k in ends) == expected
    bits = Counter((x >= t) ^ (ports[x, y, k] < 0) for x, y, k in ends)
    assert bits == Counter(labels[v] for v in (succ.keys() ^ pred.keys())-{0})
    if insert:
        assert {x >= t for x, y, sg in faces} == {False, True}
        original = len(labels)//4
        d = sum(sg for x, y, sg in faces if x >= t)
        d0 = sum(sg for x, y, sg in faces if x >= t and (x-t-2)//2 < original)
        assert d == 3*d0-1
        if len(bits) == 1:
            assert d != 0 and 1-d != 0
    if len(bits) == 1:
        assert list(bits) == [sum(sg for x, y, sg in faces if x >= t) > 0]
    return crossings, len(bits) == 1, len(ends)


def triple(succ, labels):
    n = len(labels)
    big = dict(succ)
    big.update({x+n: y+n for x, y in succ.items()})
    big.update({y+2*n: x+2*n for x, y in succ.items()})
    big[2*n] = n
    return big, labels*4


def possibilities():
    # Every partial injection on 4 vertices with source 0.
    for dst in product((None, 1, 2, 3), repeat=4):
        succ = {v: u for v, u in enumerate(dst) if u is not None}
        if 0 in succ and len(set(succ.values())) == len(succ):
            yield succ


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    halves = tile_check()
    print("25 tile states and one double-width inlet")
    total = same = crosses = endpoints = 0
    for succ in possibilities():
        for colors in product((0, 1), repeat=3):
            count, common, answers = verify(succ, (0,)+colors, halves)
            _, common3, answers3 = verify(*triple(succ, (0,)+colors), halves, insert=True)
            assert common == common3 and answers3 == 3*answers
            total += 1
            same += int(common)
            crosses += count
            endpoints += answers
    print(total, "labelled graphs,", same, "unanimous,", crosses, "crossings,",
          endpoints, "answers")
    print(total, "tripled graphs with a fixed cancelling pair")
