"""Check fixed fixtures, including an address swap that preserves all degrees."""

from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys


def imports(base):
    # Pull only the pinned terms and builders. No access to sibling work trees.
    root = "programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets"
    for name, rev, parts in [
        ("logic-path-logdegree", "d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac",
         ("compiler", "witness")),
        ("logic-path-radix", "cfad8bd783934af14f5aa207414ef4dde196b6a7",
         ("syntax", "language", "tiles", "fixtures")),
    ]:
        here = base / name
        here.mkdir()
        for part in parts:
            source = f"{rev}:{root}/{name}/{part}.py"
            (here / f"{part}.py").write_bytes(check_output(["git", "show", source]))
    sys.path.insert(0, str(base / "logic-path-logdegree"))
    from witness import Gate, stationary, build
    return Gate, stationary, build


class Sets:
    """Direct set interpretation of the unary syntax, independent of Terms.read."""
    def __init__(self, adj):
        self.adj = adj
        self.all = frozenset(range(len(adj)))
        self.live = frozenset(i for i, row in enumerate(adj) if row)
        self.cap = max(map(len, adj))
        for i, row in enumerate(adj):
            assert i not in row and all(i in adj[j] for j in row)

    def eval(self, nodes, start, stop):
        full, none = self.all, frozenset()
        out = []
        for k, (op, *args) in enumerate(nodes):
            a = out[args[0]] if args else None
            if op == "all":
                v = full
            elif op == "first":
                v = frozenset([start])
            elif op == "and":
                v = out[args[1]] if a is full else a & out[args[1]]
            elif op == "or":
                v = a | out[args[1]]
            elif op == "except":
                v = a - out[args[1]]
            elif op in ("near", "ball"):
                nbr = self.live if a is full else none.union(*(self.adj[i] for i in a))
                v = nbr if op == "near" else a | nbr
            elif op == "every":
                if len(a) > self.cap:
                    v = none
                elif not a:
                    v = full
                else:
                    v = frozenset.intersection(*(frozenset(self.adj[i]) for i in a))
            elif op == "some":
                v = full if a else none
            elif op == "one":
                v = full if len(a) == 1 else none
            else:
                raise AssertionError(op)
            out.append(v)
            if k == stop:
                break
        return out


def votes(sentence, adj, key, m, scan_all):
    test = Sets(adj)
    a = sentence.layout
    gate = key["arm", 0, a.p]
    voters = adj[gate]
    alphabet = {key["I", i] for i in range(m)}
    assert len(voters) == m+3 and alphabet <= voters
    fixed = voters - alphabet
    starts = range(len(adj)) if scan_all else sorted(voters)
    yes, lose, shape_tile = set(), [], True
    for v in starts:
        terms = test.eval(sentence.m.nodes, v, sentence.root if v in voters else sentence.frame)
        if terms[sentence.frame]:
            assert terms[sentence.center] == {key["center"]}
            assert terms[sentence.I] == alphabet and terms[sentence.bonus] == fixed
            if v in voters:
                if v in alphabet:
                    shape_tile &= bool(terms[sentence.shape] and terms[sentence.tiles])
                    if not terms[sentence.letter]:
                        lose.append(v)
                if terms[sentence.root]:
                    assert terms[sentence.root] == {v}
                    yes.add(v)
        if v in voters:
            # Cross-check the optimized reader against the direct one, node by node.
            fast = sentence.m.read(adj, v)
            for i, points in enumerate(terms):
                assert fast[i] == sum(1 << p for p in points), (v, i)
    assert len(yes) <= test.cap
    return yes, {i for i in range(m) if key["I", i] in lose}, shape_tile


def switch(adj, u, v, r, s):
    assert len({u, v, r, s}) == 4 and v in adj[u] and s in adj[r]
    assert v not in adj[r] and s not in adj[u]
    graph = [ns.copy() for ns in adj]
    for a, b in [(u, v), (r, s), (u, s), (r, v)]:
        graph[a].symmetric_difference_update({b})
        graph[b].symmetric_difference_update({a})
    assert all(len(x) == len(y) for x, y in zip(adj, graph))
    return graph


def run(base):
    Gate, stationary, build = imports(base)
    p, m = Gate(stationary(), 1), 8
    g, key, role = build(p.layout, m)
    live = len(g)
    n = 1 << (m+2)
    assert live < n-2
    g.extend(set() for _ in range(n-live))
    k = n.bit_length()
    yes, missed, good = votes(p, g, key, m, True)
    assert len(yes) == max(map(len, g)) == k and n - len(yes) >= k
    assert not missed and good
    print("Original graph:", n, "vertices,", live, "live,", len(yes), "true", flush=True)

    # Interchange two vertical digits of interior blanks in one column.
    # The two edges come from different last-letter trees. Prefix, tile,
    # membership and degree tests alone would permit the switch.
    u, v = key[2, 2], key[2, 3]
    assert any(u in role[t] and v in role[t] for t in p.layout.tags)
    wire = set(role[p.layout.wires[-1]])
    old, = g[u] & wire
    new, = g[v] & wire
    altered = switch(g, u, old, v, new)
    yes2, missed2, good2 = votes(p, altered, key, m, True)
    assert good2 and len(yes2) == 8 and missed2 == {1, 2, 3}
    assert yes - yes2 == {key["I", i] for i in missed2}
    print("Swapped last digits:", len(yes2), "true, failed selectors", sorted(missed2), flush=True)

    extra = [ns.copy() for ns in g]
    extra[-2].add(n-1)
    extra[-1].add(n-2)
    assert not votes(p, extra, key, m, True)[0]
    print("Detached live edge: all readings rejected.")


if __name__ == "__main__":
    with TemporaryDirectory() as d:
        run(Path(d))
