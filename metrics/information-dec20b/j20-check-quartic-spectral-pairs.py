"""Independent incidence check for j20-check-quartic-spectral-pairs."""

from collections import Counter
from itertools import permutations, product


def components(nodes, edges):
    adj = {x: set() for x in nodes}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    parts = []
    while adj:
        todo = {next(iter(adj))}
        seen = set()
        while todo:
            v = todo.pop()
            seen.add(v)
            todo.update(adj.pop(v) - seen)
        parts.append(seen)
    return parts


def test(trees, edges, pairs, means, protected=True):
    k, r = trees
    verts = set(product(range(r), range(k)))
    slots = {(v, i) for v in verts for i in range(4)}
    ends = {s for edge in edges for s in edge}
    assert len(ends) == 2 * len(edges) and ends <= slots
    nodes = list(pairs) + [(v,) for v in means]
    m = len(nodes)
    owner = {v: a for a, node in enumerate(nodes) for v in node}
    assert len(owner) == 2 * len(pairs) + len(means)
    assert all(u[0] != v[0] for u, v in pairs)
    live = verts - owner.keys()
    # Keep the four positions distinct. Live vertices retain all four ports.
    split = edges + [((u, i), (v, i)) for u, v in pairs for i in range(4)]
    split += [((v, 0), (v, i)) for v in live for i in (1, 2, 3)]
    parts = components(slots, split)
    label = {s: m + b for b, sub in enumerate(parts) for s in sub}
    incidences = [(a, label[node[0], i]) for a, node in enumerate(nodes)
                  for i in range(4)]
    assert len(components(range(m + len(parts)), incidences)) == 1
    excess = len(incidences) + 1 - m - len(parts)
    assert excess >= 0
    external = Counter(label[s] for s in slots - ends)
    external.update(label[v, i] for v in means for i in range(4))
    occupied = {label[v, 0] for v in live}
    free = set(label.values()) - occupied
    assert all(external[b] in (0, 2) for b in free)
    lost = sum(external[b] == 2 for b in free)
    j, c, f = len(live), len(occupied), len(free)
    if not j:
        return "scalar"
    live_ends = sum(external[b] for b in occupied)
    assert live_ends == len(slots - ends) + 4 * len(means) - 2 * lost
    assert live_ends % 2 == 0
    cycles = j + c - live_ends // 2
    assert cycles >= 0
    power = 2 * (f - 3 * m) + c - cycles
    assert power == 2 - c - cycles - 2 * excess
    if power <= 0:
        return "bounded"
    assert c == 1 and not cycles and excess == 0
    root, = occupied
    for branch in components(set(range(m + len(parts))) - occupied,
                             [(a, b) for a, b in incidences if b != root]):
        assert sum(a in branch and b == root for a, b in incidences) == 1
    if means:
        assert lost >= 1
        return "inserted"
    if lost:
        return "lost"
    if protected:
        assert j >= k + r - 1
    return ("trim", j)


def star(a, b, left=2, right=3):
    # Anchors at central slot 3 and leaf 1 slot 3. Trims share copy 1.
    links = [(((u, 0), v - 1), ((u, v), 0)) for u in range(3)
             for v in range(1, 4)]
    pairs = [((0, left), (1, left)), ((1, right), (2, right))]
    for (v, w), perm in zip(pairs, (a, b)):
        for i, j in enumerate(perm, start=1):
            assert v[1] != 1 or max(i, j) < 3
            links.append(((v, i), (w, j)))
    return links, pairs


def main():
    tally = Counter()
    perms = list(permutations([1, 2, 3]))
    for a, b in product(perms, repeat=2):
        edges, pairs = star(a, b)
        for flags in product(range(5), repeat=2):
            # Pair, keep both live, replace either endpoint or replace both.
            contracted = [pair for pair, t in zip(pairs, flags) if t == 0]
            means = [v for pair, t in zip(pairs, flags)
                     for h, v in enumerate(pair) if t in (h + 2, 4)]
            result = test((4, 3), edges, contracted, means)
            tally[result] += 1
    edges, pairs = star((1, 2), (1, 2, 3), left=1)
    assert test((4, 3), edges, pairs, []) == "lost"
    # Two copies of a four-vertex path, both anchors on vertex zero.
    edges = [(((u, v), 1), ((u, v + 1), 0)) for u in range(2)
             for v in range(3)]
    pairs = [((0, v), (1, v)) for v in (1, 2, 3)]
    edges += [((v, i), (w, i)) for v, w in pairs
              for i in range(1 if v[1] == 3 else 2, 4)]
    assert test((4, 2), edges, pairs, [], False) == ("trim", 2)
    assert tally[("trim", 8)] == 1
    # Four copies, two vertices each with anchors in slot 1 of each.
    # Pairing A,B disconnects C,D. Planting both C vertices promotes D.
    edges = [(((u, 0), 0), ((u, 1), 0)) for u in range(4)]
    edges += [(((0, 0), 2), ((2, 0), 2)), (((1, 0), 3), ((3, 0), 3)),
              (((0, 1), 2), ((1, 1), 2))]
    pairs = [((0, v), (1, v)) for v in (0, 1)]
    assert test((2, 4), edges, pairs, []) == "bounded"
    assert test((2, 4), edges, pairs, [(2, 0), (2, 1)]) == "inserted"
    print(tally, "lost anchor OK, bad path 4 -> 2")


if __name__ == "__main__":
    main()
