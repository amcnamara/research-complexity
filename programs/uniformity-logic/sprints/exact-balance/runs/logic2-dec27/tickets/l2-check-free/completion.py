"""Compare the union completion criterion with all graphs on five nonisolate labels.
The fixed isolated label is omitted. There are no compiler or vote predicates here.
"""
from itertools import combinations

LABELS = frozenset(range(2, 7))
PAIRS = tuple(combinations(sorted(LABELS), 2))


def subsets(items):
    for i in range(len(items)+1):
        yield from combinations(items, i)


def adjacency(edges):
    adj = {x: set() for x in LABELS}
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    return adj


def boundary_data(x, adj, edges, radius):
    # The ball gives its vertices, strict interior and all induced edges.
    seen = frozenset({x})
    for _ in range(radius):
        interior = seen
        seen = seen.union(*(adj[v] for v in seen))
    return (seen, interior, frozenset((a, b) for a, b in edges if a in seen and b in seen))


def test(radius):
    loose, strict = set(), set()
    for edges in subsets(PAIRS):
        adj = adjacency(edges)
        if any(len(row) > 3 for row in adj.values()):
            continue
        alive = sorted(x for x in LABELS if adj[x])
        balls = {x: boundary_data(x, adj, edges, radius) for x in alive}
        for query in subsets(alive):
            record = tuple((x, balls[x]) for x in query)
            loose.add(record)
            if len(alive) == len(LABELS):
                strict.add(record)
    single_yes = single_no = 0
    for record in loose:
        used = frozenset().union(*(b[0] for _, b in record))
        inner = frozenset().union(*(b[1] for _, b in record))
        mandatory = frozenset().union(*(b[2] for _, b in record))
        deg = adjacency(mandatory)
        one = len(LABELS-used) == 1
        possible = not one or any(len(deg[x]) < 3 for x in used-inner)
        assert possible == (record in strict)
        single_yes += one and possible
        single_no += one and not possible
    assert single_yes and single_no
    return len(loose), len(strict), single_yes, single_no


if __name__ == "__main__":
    for r in (1, 2):
        print("radius, loose, strict, one extra yes, one extra no", r, test(r))
