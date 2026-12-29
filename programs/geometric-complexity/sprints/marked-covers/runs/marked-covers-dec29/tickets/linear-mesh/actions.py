"""Replay fixed published tuples through the exact printed mesh. Run without -O."""

from itertools import combinations

from mesh import Page, Printer, adjacent, cap
from transport import (Transport, directed, edge_table, literal, normalize,
                       recover, winding)

linear = adjacent("linear-diagram", "linear")
r = adjacent("framed-period", "replay")


class Group:
    one = r.ONE
    mul, inv = staticmethod(r.mul), staticmethod(r.inv)


def propagate(data, top):
    """Compute all geometric end labels from a given tuple."""
    state = list(top)
    geom = {f"t{i+1}": x for i, x in enumerate(top)}
    for j, index in enumerate(data["crossings"]):
        i = abs(index)-1
        x, y = state[i:i+2]
        geom[f"x{j}N"], geom[f"x{j}E"] = x, y
        state[i:i+2] = (y, r.frame(x, y)) if index > 0 else (r.frame(y, r.inv(x)), x)
        geom[f"x{j}W"], geom[f"x{j}S"] = state[i:i+2]
    assert all(state[i] == r.inv(state[i ^ 1]) for i in range(len(state)))
    geom.update({f"b{i+1}": x for i, x in enumerate(state)})
    return geom


def test_winding(p):
    t = Printer(p)
    m, w = len(p.rims), p.writhe
    z = {}
    for block, phi in winding(t):
        for tet in block:
            for a, b in combinations(tet, 2):
                v = phi[b]-phi[a]
                assert z.setdefault((a, b), v) == v
                assert z.setdefault((b, a), -v) == -v
    grid = cap.surface(0, m)
    for j in range(4):
        assert sum(z[grid(i, j), grid(i+1, j)] for i in range(m)) == 1-15*w
    for i in range(m):
        assert sum(z[grid(i, j), grid(i, j+1)] for j in range(4)) == -15
    print("writhe, winding periods", w, 1-15*w, -15)


def compare(data, top, fills, *, words=False):
    page = Page(data)
    geom = propagate(data, top)
    _, h, mu = Transport(page, Group, geom).boundary_values()
    old = r.trace(top, data["crossings"])
    assert (h, mu, page.writhe) == (old[3], top[0], old[4])
    assert (r.mul(mu, r.power(h, 15)) == r.ONE) == fills
    if fills:
        assert h != r.ONE
    else:
        try:
            edge_table(page, Group, geom)
        except ValueError as ex:
            assert "does not fill" in str(ex)
        else:
            raise AssertionError("accepted unfilled action")
    table = edge_table(page, Group, geom, include_cap=fills, normalize_tree=False)
    assert recover(page, Group, table) == geom
    if words:
        raw = literal(page)
        alphabet = [geom[s] for s in sorted(page.numbers)]
        assert set(raw) == set(table)
        for e, w in raw.items():
            assert r.read(alphabet, w) == table[e]
        print("literal reverse edges, max reduced length", len(raw), max(map(len, raw.values())))
        del raw
    parent = normalize(Group, table)
    assert recover(page, Group, table) == geom
    assert all(directed(Group, table, a, b) == r.ONE
               for b, a in parent.items() if a is not None)
    print("crossings, edges, vertices, ports, writhe, fills",
          len(data["crossings"]), len(table), len(parent), len(geom), page.writhe, fills)
    if words:
        # Replay on every triangle of every serialized simplex after normalization.
        for tet in Printer(page).tetrahedra():
            for a, b, c in combinations(sorted(tet), 3):
                assert r.mul(table[a, b], table[b, c]) == table[a, c]


def tests():
    for a in (2, -2):
        p = Page(linear.replace(dict(strands=4, crossings=[a]), 2))
        test_winding(p)
    x, y = r.perm((1, 2, 3)), r.perm((3, 4, 5))
    compare(dict(strands=4, crossings=[2]*5), [x, r.inv(x), r.inv(y), y], False)
    top = r.pairs(r.A, r.M, r.B)
    small = dict(strands=6, crossings=r.expand(r.six(2, 3, 5)))
    compare(small, top, True, words=True)
    source = dict(strands=6, crossings=r.expand(r.six(30, 3, 5)))
    compare(source, top, True)
    changed = linear.replace(source, 60)
    assert r.trace(top, source["crossings"])[:4] == r.trace(top, changed["crossings"])[:4]
    assert len(changed["crossings"]) == 992
    case = Page(changed)
    test_winding(case)
    compare(changed, top, True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    tests()
