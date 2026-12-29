"""Check the alignment word calculation on actual based edges at the second hour.

Run from the checkout with python3 -B. Only the used raw edges are retained.
All four two-bit actions travel together through the same mesh.
"""
from functools import cache
from itertools import pairwise, product
from pathlib import Path
import runpy
import sys


HERE = Path(__file__).resolve().parent
TICKETS = HERE.parent / "tickets"
sys.path.insert(0, str(TICKETS / "short-stems"))
import stems
import actions

family = runpy.run_path(str(TICKETS / "single-fibers" / "family.py"))
words = runpy.run_path(str(HERE / "2026-12-29-170405-tables.py"))


def replay(n=2):
    if not __debug__:
        raise RuntimeError("enable assertions")
    data = family["marked"](n)
    assert len(data["crossings"]) == 2401*n + 970
    page = stems.mesh.Page(data)
    routes = stems.Routes(stems.Ball(page).header())
    # A top down-meridian index, a physical port and a mesh word index differ.
    tags = [f"t{i}" for i in data["top_down_slots"]]
    indices = {i: routes.names.index(tag)+1 for i, tag in enumerate(tags, 1)}
    paths = [routes.geometric(tag) for tag in tags]
    used = {stems.key(edge) for path in paths for edge in pairwise(path)}
    k = (len(page.cells)-1).bit_length()
    bound = 56*k + 32
    assert all(p[0] == p[-1] == 5 and len(p)-1 <= bound for p in paths)
    print("crossings, page cells, used edges, bound", len(data["crossings"]),
          len(page.cells), len(used), bound, flush=True)

    rows = range(1 << n)
    identity, h = words["e"], words["h"]
    tuples = [words["labels"](n, x) for x in rows]

    class Joint:
        one = tuple(identity for _ in rows)

        @staticmethod
        @cache
        def mul(a, b):
            return tuple(actions.Group.mul(g, f) for g, f in zip(a, b, strict=True))

        @staticmethod
        @cache
        def inv(a):
            return tuple(actions.Group.inv(g) for g in a)

    actions_by_row = []
    for labels in tuples:
        # The mate on the cap carries the inverse geometric label.
        top = [a for g in labels for a in (g, actions.Group.inv(g))]
        actions_by_row.append(actions.propagate(data, top))
    geometric = {t: tuple(a[t] for a in actions_by_row) for t in page.ports}
    raw = stems.edge_table(page, Joint, geometric, retain=used, normalize_tree=False)
    assert raw.keys() == used
    for j, path in enumerate(paths):
        assert stems.transport.evaluate(Joint, raw, path) == tuple(t[j] for t in tuples)

    def read(word):
        mesh_word = [indices[abs(i)] * (1 if i > 0 else -1) for i in word]
        walk = routes.edge_walk(mesh_word)
        assert walk[0] == walk[-1] == 5 and len(walk)-1 <= len(word)*bound
        return stems.transport.evaluate(Joint, raw, walk), len(walk)-1

    for probe in data["probes"]:
        values, _ = read(probe["word"])
        assert values == tuple(h if sum((x >> (i-1)) & 1 for i in probe["indices"]) % 2
                               else identity for x in rows)
    lengths = []
    for bits in product((0, 1), repeat=len(rows)):
        word = words["switch"](words["rotations"](bits))
        actual, cost = read(word)
        assert actual == tuple(h if b else identity for b in bits)
        lengths.append(cost)
    print("binary tables, maximum edges in this sample", len(lengths), max(lengths))

    # Reversing the order of the last two products must be visible in this frame.
    x, y = words["X"], words["Y"]
    target = (identity, h, words["mul"](x, y), words["mul"](y, x))
    assert target[2] != target[3]
    word = words["simultaneous"](target)
    actual, cost = read(word)
    assert actual == target
    print("four actions, noncommuting test, letters and edges", len(word), cost)
    wrong = routes.geometric("t4")
    assert geometric["t4"] != geometric["t7"] and wrong != paths[-2]
    print("using physical port four for top down-meridian four changes the readings")


if __name__ == "__main__":
    replay()
