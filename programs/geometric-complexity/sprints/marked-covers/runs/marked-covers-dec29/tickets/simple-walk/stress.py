"""Check arbitrary pairings and stream a nontrivial hierarchical print."""

from array import array
from collections import Counter
from itertools import combinations, groupby, product

from network import Router, compile_walk, edge
from simple import build


def pairings(xs):
    if not xs:
        yield []
    else:
        for j in range(1, len(xs)):
            for rest in pairings(xs[1:j]+xs[j+1:]):
                yield [(xs[0], xs[j]), *rest]


def check(router):
    g = router.graph
    degree = Counter(v for e in g.edges for v in e)
    expected = {edge(i, j) for i, j in router.turns}
    meetings = {}
    seen = Counter()
    for u, holes in enumerate(router.holes):
        for v, wires in holes.items():
            if v is not None:
                assert wires == router.holes[v][u]
            for label in wires:
                seen[u, label] += 1
    assert set(seen.values()) == {2}
    for i, j in router.turns:
        v, w = router.station[i], router.station[j]
        assert ('t', j) in router.holes[v][w]
        assert ('t', j) in router.holes[v][None] and ('t', j) in router.holes[w][None]
        meetings[edge(i, j)] = v, w
    assert meetings.keys() == expected
    return (len(g.parent), len(g.paths), max(degree.values()),
            max(len(row) for d in router.holes for row in d.values()),
            max(sum(map(len, d.values()))//2 for d in router.holes))


def plans():
    arms = {1: [0, 1, 2], 2: [3, 4, 5, 6], 3: [7, 8, 9]}
    peak = [0]*5
    total = 0
    for turns in pairings(list(range(10))):
        check(Router(arms, turns))
        r = Router(arms, turns, force_network=True)
        peak = list(map(max, peak, check(r)))
        total += 1
    assert total == 945
    print("all ten-terminal matchings, peak plan", total, *peak)
    for w in (10, 64, 512):
        _, a, t = compile_walk([0, 1]*(w//2)+[0])
        for u in (0, 1):
            print("W, vertex, host vertices, chords, degree, wires per hole and block",
                  w, u, *check(Router(a[u], t[u], force_network=True)))


def timeline(walk):
    steps, arms, turns = compile_walk(walk)
    total, paths, degree = 0, 0, 0
    for v in arms:
        r = Router(arms[v], turns[v])
        n, b, d, _, _ = check(r)
        assert n == 1+2*len(turns[v])
        assert d <= 4*len(arms[v])+4
        assert b <= (1+len(arms[v]))*(n-1)
        assert all(len(p) == 3 for p in r.graph.paths)
        total += n
        paths += b
        degree = max(degree, d)
    assert total == 2*len(steps)+len(arms)
    return len(steps), total, paths, degree


def timelines():
    total = 0
    for k in range(8):
        for ids in product(range(3), repeat=k):
            walk = [0]
            for i in ids:
                walk.append((walk[-1]+i+1) % 4)
            if walk[-1]:
                walk.append(0)
            timeline(walk)
            total += 1
    print("small time orders", total)
    for walk in ([0, 1]*10000+[0], [0,1,2,0,3,1,0,2,1,3]*333+[0],
                 [0,1,0,3,0,2,0,3,0,4,0,2,0,1,0,4,0]):
        print("W, vertices, chords, max degree", *timeline(walk))


class Ledger:
    """Track every vertex incidence and image without keeping the emitted list."""
    def __init__(self):
        self.visits = array("I")
        self.image = bytearray()
        self.count = 0

    def __setitem__(self, i, v):
        assert len(self.image) == i
        self.image.append(v)
        self.visits.append(0)

    def record(self, tet):
        self.count += 1
        for x in tet:
            self.visits[x] += 1


def stream(force):
    m = Ledger()
    walk = 5*[0, 1]+[0]
    cycle = build(list(combinations(range(5), 4)), walk, m.record, m, force_network=force)
    assert [v for v, _ in groupby(m.image[x] for x in cycle)] == walk
    assert sum(m.visits) == 4*m.count and min(m.visits) >= 4
    print("forced network, tets, vertices, star, cycle", force, m.count, len(m.visits),
          max(m.visits), len(cycle)-1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    timelines()
    plans()
    stream(False)
    stream(True)
