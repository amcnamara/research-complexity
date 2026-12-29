"""Replay an actual signed down port from the published short-stems mesh."""
from array import array
from itertools import groupby, pairwise
from pathlib import Path
import sys

from simple import build

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "short-stems"))
import stems


class Projection:
    def __init__(self):
        self.labels = array("I")
        self.tetrahedra = 0

    def __setitem__(self, x, y):
        assert x == len(self.labels)
        self.labels.append(y)

    def record(self, tet):
        self.tetrahedra += 1


def down_walk(header, word):
    routes = stems.Routes(header)
    codes = {tag: i+1 for i, tag in enumerate(routes.names)}
    return routes.edge_walk([(1 if j > 0 else -1)*codes[f"t{2*abs(j)-1}"] for j in word])


def test():
    linear = stems.mesh.adjacent("linear-diagram", "linear")
    data = linear.replace(dict(strands=2, crossings=[]), 2)
    page = stems.mesh.Page(data)
    header = stems.Ball(page).header()
    assert page.travel["t1"] == 1
    walk = down_walk(header, [-1])
    assert walk == stems.Routes(header).geometric("t1")[::-1]
    projection = Projection()
    tets = list(stems.tetrahedra(page))
    cycle = build(tets, walk, projection.record, projection)
    image = [a for a, _ in groupby(projection.labels[x] for x in cycle)]
    assert image == walk
    print("C, old tets, W, distinct edges, new tets, vertices, length",
          len(data["crossings"]), len(tets), len(walk)-1,
          len(set(tuple(sorted(e)) for e in pairwise(walk))),
          projection.tetrahedra, len(projection.labels), len(cycle)-1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    test()
