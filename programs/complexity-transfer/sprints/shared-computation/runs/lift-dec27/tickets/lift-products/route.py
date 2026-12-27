"""Check first hits on a once-subdivided range-two tuple network for K4.

A symbolic basis vector represents each independent Bob table entry.
Checking the boundary of each coefficient checks every table simultaneously.
Run with python3 -B route.py, without optimization.
"""
from collections import defaultdict
from itertools import combinations, count, product

base = list(combinations(range(4), 2))
stars = {v: [e for e in base if v in e] for v in range(4)}
ids = count()
centers = {(v, a): next(ids) for v in stars for a in product(range(2), repeat=3)}
links = defaultdict(list)


def arm(e, j, leaves):
    root = next(ids)
    if len(leaves) == 1:
        links[e, j].append((root, leaves[0]))
    else:
        mid = len(leaves) // 2
        for part in (leaves[:mid], leaves[mid:]):
            links[e, j].append((root, arm(e, j, part)))
    return root


for edge in base:
    for bit in range(2):
        ends = [arm(edge, bit, [z for (v, a), z in centers.items()
                                if v == w and a[stars[w].index(edge)] == bit])
                for w in edge]
        links[edge, bit].append(tuple(ends))

nodes = len({v for tree in links.values() for segment in tree for v in segment})
edges = sum(map(len, links.values()))
assert (nodes, edges) == (200, 252)
trees = {}
physical = set()
for key, tree in links.items():
    adj = defaultdict(set)
    for a, b in tree:
        middle = next(ids)
        for end in (a, b):
            seg = (end, middle)
            assert seg not in physical
            physical.add(seg)
            adj[end].add(middle)
            adj[middle].add(end)
    assert len(adj) == 2 * len(tree) + 1
    trees[key] = adj


def boundary(adj, start, goal):
    """XOR endpoint masks along the unique enabled physical path."""
    stack = [(start, -1, 0)]
    seen = set()
    hit = None
    while stack:
        v, parent, mask = stack.pop()
        assert v not in seen
        seen.add(v)
        if v == goal:
            hit = mask
        for w in adj[v]:
            if w != parent:
                stack.append((w, v, mask ^ (1 << v) ^ (1 << w)))
    assert hit is not None and len(seen) == len(adj)
    return hit


hits = set()
choices = zero = at_selected = checks = 0
for (removed, address), adj in trees.items():
    others = [e for e in base if e != removed]
    for row in product(range(2), repeat=len(others)):
        selectors = dict(zip(others, row))
        selectors[removed] = address
        selected = {v: centers[v, tuple(selectors[e] for e in star)]
                    for v, star in stars.items()}
        for e in others:
            a, b = (selected[v] for v in e)
            # The unselected address transmits the zero coefficient.
            assert boundary(trees[e, selectors[e]], a, b) == (1 << a) ^ (1 << b)
            checks += 1
        for hit in adj:
            hits.add(hit)
            for w in removed:
                goal = selected[w]
                # Any pre-entry path has reduced the residual to this singleton.
                actual = (1 << hit) ^ boundary(adj, hit, goal)
                assert actual == 1 << goal
                choices += 1
                zero += hit == goal
                at_selected += hit in selected.values()
assert len(hits) == nodes + edges and 0 < zero < at_selected
print("nodes edges hits rows-with-hit-and-endpoint empty-charge-paths"
      " selected-center-hits data-boundaries")
print(nodes, edges, len(hits), choices, zero, at_selected, checks)
