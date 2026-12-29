"""Join all subset copies on small physically realizable boards."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
from random import Random
from runpy import run_path

from routing import Tree

tiles = run_path(str(Path(__file__).resolve().parents[1]/"bit-correction-count"/"tiles.py"))
T = tiles["T"]
N = 4
X, Y, A, B = "XYAB"
BOXES = (X, Y, A, B)
source = "source"
seam = {X: Y, Y: X, A: B, B: A}
steps = tiles["step"]


@cache
def validate(state):
    grid = tiles["fill"](state)
    for side, z in enumerate(state):
        assert tiles["wall"](grid, side) == tiles["target"](side, z)
    faces = tiles["audit"](grid)
    assert all(sw == 0 for sw, _ in faces)
    assert sum(z*num for (_, z), num in faces.items()) == sum(state)
    return sum(faces.values())


def layout(mode, upper, rng):
    # Each block is a side-108 tile. The four boxes border the middle seam.
    states = {c: [0]*4 for c in product(BOXES, range(N), range(N))}
    left_pin, right_guard, supplied = (X, 3, 0), (Y, 0, 0), (A, 0, 0)
    reserved = {left_pin, right_guard, supplied}

    def step(box, x, y, side, z):
        dx, dy = steps[side]
        other = box
        if x+dx not in range(N):
            assert (box in (X, A) and dx == 1) or (box in (Y, B) and dx == -1)
            other = seam[box]
        first, second = states[box, x, y], states[other, (x+dx) % N, y+dy]
        assert first[side] == second[side ^ 2] == 0
        first[side], second[side ^ 2] = z, -z

    states[left_pin][0] = 1
    step(X, 3, 0, 2, -1)
    if mode == "through":
        step(X, 3, 1, 1, -1)
    if mode in ("two exits", "two entrances"):
        step(X, 3, 2, 1, -1)
        step(X, 3, 3, 1, 1 if mode == "two entrances" else -1)
        if mode == "two entrances":
            step(Y, 0, 2, 2, -1)
    red = mode in ("through", "two exits")
    for i in range(upper):
        step(A, 3, i, 1, -1 if red else 1)

    def charge(box):
        return sum(sum(v) for (name, _, _), v in states.items() if name == box)

    for box in BOXES:
        if not charge(box) or rng is None:
            continue
        for x, y, side in product(range(N), range(N), (1, 2)):
            dx, dy = steps[side]
            if x+dx >= N or y+dy >= N or (box, x, y) in reserved:
                continue
            if (box, x+dx, y+dy) in reserved or not rng.randrange(3):
                continue
            step(box, x, y, side, rng.choice((-1, 1)))
    assert states[left_pin] == [1, 0, -1, 0]
    assert not any(states[right_guard]) and not any(states[supplied])
    assert sum(map(charge, BOXES)) == 1
    assert (charge(Y)+charge(B) > 0) == red
    for box in BOXES:
        if charge(box):
            assert ((box in (Y, B)) ^ (charge(box) < 0)) == red
    for c, state in states.items():
        if c not in reserved:
            faces = validate(tuple(state))
            assert not faces or charge(c[0]) != 0
    # The two special corner tiles and the detached pair use the earlier
    # exhaustive wall and face test in tiles.check().
    return states, red


def block_data(box, states):
    tree = Tree(2, T)
    key = {}
    for x, y in product(range(N), repeat=2):
        for side, z in enumerate(states[box, x, y]):
            if not z:
                continue
            pin = box == X and (x, y, side) == (3, 0, 0)
            j = T-1 if pin else T//2-1
            # A physical side edge in positive coordinate order.
            edge = (("h", x*T+j, y*T), ("v", (x+1)*T, y*T+j),
                    ("h", x*T+j, (y+1)*T), ("v", x*T, y*T+j))[side]
            raw = z if side < 2 else -z
            assert tree.edges.setdefault(edge, raw) == raw
            pos = side*T+(j if side < 2 else T-1-j)
            key[(0, x, y), pos] = (box, x, y, side)
    ends, pairs = tree.audit(Counter())
    arcs = []
    for v in tree.nodes:
        if v[0]:
            continue
        data = tree.full(v)
        plus, minus = ([key[v, i] for i, z in enumerate(data) if z == s]
                       for s in (1, -1))
        arcs.extend(zip(plus, minus))
    for s, t in pairs.items():
        u, v = key[ends[s]], key[ends[t]]
        if states[u[:3]][u[-1]] > 0:
            assert states[v[:3]][v[-1]] == -1
            arcs.append((u, v))
    unmatched = {key[end] for s, end in ends.items() if s not in pairs}
    return list(key.values()), arcs, unmatched


def target(port):
    box, x, y, side = port
    dx, dy = steps[side]
    if y+dy == -1:
        assert port == (X, 3, 0, 0)
        return source
    return (box if x+dx in range(N) else seam[box], (x+dx) % N, y+dy, side ^ 2)


def order(port):
    _, x, y, side = port
    return side, (x, y, -x, -y)[side]


def board(states, red, stats):
    s, p = {}, {}
    known, expected = {source}, set()

    def link(u, v, direction):
        if direction < 0:
            u, v = v, u
        assert u != v and u not in s and v not in p
        s[u], p[v] = v, u

    def z(u):
        return states[u[:3]][u[-1]]

    for box in BOXES:
        terms, arcs, unmatched = block_data(box, states)
        ports = sorted((u for u in terms if target(u)[0] != box), key=order)
        assert len(ports) <= 3
        if not sum(map(z, ports)):
            assert not unmatched
        if box == X:
            xp = ports
        for size in range(1, len(ports)+1):
            for tag in combinations(ports, size):
                rev = 1 if size % 2 else -1
                known.update((u, tag) for u in terms)
                expected.update((u, tag) for u in unmatched)
                for u, v in arcs:
                    link((u, tag), (v, tag), rev)
                for u in terms:
                    v = target(u)
                    if u not in ports:
                        if z(u) == -1:
                            assert z(v) == 1
                            link((u, tag), (v, tag), rev)
                    elif tag == (u,):
                        if v == source:
                            link(source, (u, tag), 1)
                        elif z(u) == -1:
                            link((u, tag), (v, (v,)), 1)
                    elif u in tag:
                        other = tuple(w for w in tag if w != u)
                        link((u, other), (u, tag), z(u)*rev)

    assert set(p) | set(s) == known and source not in p and source in s
    assert p[s[source]] == source
    succ = lambda v: s.get(v, v)
    pred = lambda v: p.get(v, v)
    answers = {v for v in known | {"padding"}
               if (pred(succ(v)) == v) != (succ(pred(v)) == v)}
    assert answers == expected | {source}
    assert sum((v in p)-(v in s) for v in expected) == 1

    def accepts(u, tag, word):
        return (u[0] == X and len(word) == 3 and all(a in xp for a in word)
                and order(word[0]) < order(word[1]) < order(word[2])
                and sum(map(z, word)) == -z(tag[0]))

    words = set()
    here = 0
    for u, tag in expected:
        vote = (u[0] in (Y, B)) ^ (z(tag[0]) < 0)
        good = [w for w in product(xp, repeat=3) if accepts(u, tag, w)]
        assert len(good) <= 1 and vote ^ bool(good) == red
        words.update(good)
        here += len(good)
    assert len(words) <= 1
    stats.update({"boards": 1, "red": int(red), "answers": len(expected),
                  "detached": len(expected)-1, "flips": here})
    return len(expected), here


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stats = Counter()
    rng = Random(72017)
    tiles["check"]()
    for mode in ("pin", "through", "two exits", "two entrances"):
        for upper in (1, 3):
            for trial in range(4):
                count = board(*layout(mode, upper, rng if trial else None), stats)
                if trial == 0:
                    print(mode, upper, count)
    print(dict(stats))
