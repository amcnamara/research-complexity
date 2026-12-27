"""Check rooted FO2 types by the full matrix of assignments to both names.

No calls to the reviewed transfer implementation. All graphs have labels
0 through n-1 and are given by symmetric lists of neighbor sets.
"""
from itertools import combinations


def graph(n, edges=()):
    g = [set() for _ in range(n)]
    for x, y in edges:
        assert x != y
        g[x].add(y)
        g[y].add(x)
    return g


def union(*graphs):
    out = []
    for g in graphs:
        base = len(out)
        out.extend({base + x for x in row} for row in g)
    return out


def path(n):
    return graph(n, ((x, x+1) for x in range(n-1)))


def pairs(n):
    assert n % 2 == 0
    return graph(n, ((i, i+1) for i in range(0, n, 2)))


def fill(n):
    assert n >= 2
    return pairs(n) if n % 2 == 0 else union(path(3), pairs(n-3))


def component(g, root, radius):
    seen = {root}
    for _ in range(radius):
        seen |= set().union(*(g[x] for x in seen))
    labels = [root] + sorted(seen - {root})
    rank = {x: i for i, x in enumerate(labels)}
    return [{rank[y] for y in g[x] & seen} for x in labels]


class Game:
    def __init__(self, q):
        self.keys = [{} for _ in range(q)]

    def signature(self, g, root):
        # The four atomic bits describe a full assignment (x,y). Both
        # choices of name to rebind are available at every later round.
        vs = range(len(g))
        table = [[(x == y) + 2*(y in g[x]) + 4*(x == root) + 8*(y == root)
                  for y in vs] for x in vs]
        result = [table[root][root]]
        for shared in self.keys:
            rows = list(map(frozenset, table))
            cols = list(map(frozenset, zip(*table)))
            table = [[shared.setdefault((atom, r, c), len(shared))
                      for atom, c in zip(row, cols)] for row, r in zip(table, rows)]
            result.append(table[root][root])
        return tuple(result)


def matchings():
    # At degree one the two rooted orbits are endpoint and isolate.
    # Compare the set of ordered pairs of rank types at the two counts.
    q, limit = 3, 96
    game = Game(q)
    B = q + 2
    K = B + 3
    cases = shifts = high = 0
    inventory = {}
    for n in range(1, limit+1):
        choices = []
        for m in range(2, n, 2):
            iso = n-m
            g = union(pairs(m), graph(iso))
            choices.append((min(m, iso), game.signature(g, 0), game.signature(g, m)))
            cases += 1
        for k in range(1, (n-5)//(2*B)+1):
            inventory[n, k] = {(x, y) for count, x, y in choices if count >= k}

    for (n, k), available in inventory.items():
        count = min(k, K)
        size = 2*B*count + 5
        if k <= 2:
            size += (n-size) % 2
        assert available == inventory[size, count]
        shifts += size != n
        high += k > K
    for k in (1, 2, 3):
        n = 2*B*k + 5
        assert (inventory[n, k] != inventory[n+1, k]) == (k <= 2)
    print("mixed matchings", cases, "queries", len(inventory),
          "resized", shifts, "reduced count", high)


def mixed():
    tests = 0
    for d, q in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3)]:
        B = sum(d**j for j in range(q+2))
        K = B + d + 2
        game = Game(q)
        star = graph(d+1, ((0, v) for v in range(1, d+1)))
        clique = graph(d+1, combinations(range(d+1), 2))
        line = path(2*q+9)
        ring = graph(2*q+3, ((x, (x+1) % (2*q+3)) for x in range(2*q+3)))
        host = union(line, star, ring, clique, path(K))
        indices = (0, 1, q+3, len(line), len(line)+1, len(line)+len(star))
        for isolates in (0, 1, 2, 3, 8):
            src = union(host, graph(isolates))
            I = min(isolates, 3)
            want = {x: game.signature(src, x) for x in indices}
            if isolates:
                at_iso = game.signature(src, len(host))
            # Copy two balls, including with overlap in the source. The
            # target loses some incident edges and gains a new remote part.
            for x, y in zip(indices, indices[1:]):
                a = component(src, x, q+1)
                b = component(src, y, q+1)
                assert all(a) and all(b) and max(len(a), len(b)) <= B
                n = 2*B + 5
                dst = union(a, b, graph(I), fill(n-len(a)-len(b)-I))
                assert len(dst) == n and max(map(len, dst)) <= d
                assert sum(bool(v) for v in dst) >= K
                assert game.signature(dst, 0) == want[x]
                assert game.signature(dst, len(a)) == want[y]
                if isolates:
                    assert game.signature(dst, len(a)+len(b)) == at_iso
                tests += 1
    print("paired rooted transfers", tests)


def controls():
    game = Game(3)
    # An unmarked isolate, a second unmarked isolate and the lack of a
    # positive nonneighbor can all be visible from identical root balls.
    edge_crowd = pairs(24)
    assert game.signature(edge_crowd, 0) != game.signature(union(edge_crowd, graph(1)), 0)
    iso = [game.signature(union(graph(i), edge_crowd), 0) for i in range(1, 6)]
    assert len(set(iso[:3])) == 3 and len(set(iso[2:])) == 1
    triangle = graph(3, combinations(range(3), 2))
    tight = union(graph(1), triangle)
    assert game.signature(tight, 0) != game.signature(union(tight, pairs(2)), 0)
    # Small nonisolated part, including a zero cap on degree.
    for core in ([], path(2), triangle, path(4)):
        g, h = union(core, graph(3)), union(core, graph(41))
        for r in range(len(core)+1):
            assert game.signature(g, r) == game.signature(h, r)
    print("isolate, nonneighbor and small-core controls passed")


if __name__ == "__main__":
    matchings()
    mixed()
    controls()
