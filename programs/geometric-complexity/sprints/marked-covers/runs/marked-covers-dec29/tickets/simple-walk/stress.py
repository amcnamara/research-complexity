"""Check arbitrary pairings and stream a nontrivial hierarchical print."""

from array import array
from collections import Counter
from itertools import combinations, groupby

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
    plans()
    stream(False)
    stream(True)
