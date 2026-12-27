"""Verify decompositions of the earlier shuffled port fixtures. Run with python3 -B."""
from collections import Counter
from pathlib import Path
import sys

sprints = Path(__file__).resolve().parents[5]
old = sprints / "bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares"
sys.path.insert(0, str(old))
# replay checks the four inherited generator file hashes on import.
from replay import catalogue, make, positions, reader, size, voters


def edge(a, b):
    return min(a, b), max(a, b)


def paths(graph, hubs):
    """Peel the trees and trace the remaining maximal chains including loops."""
    work = [r.copy() for r in graph]
    todo = [x for x, row in enumerate(work) if len(row) <= 1]
    peel = []
    while todo:
        x = todo.pop()
        y = work[x].pop() if work[x] else None
        peel.append((x, y))
        if y is not None:
            work[y].remove(x)
            if len(work[y]) == 1:
                todo.append(y)
    assert {x for x, r in enumerate(work) if len(r) == 3} == hubs
    chains = []
    for a in hubs:
        while work[a]:
            p = [a]
            while True:
                x = p[-1]
                y = work[x].pop()
                work[y].remove(x)
                p.append(y)
                if y in hubs:
                    break
                assert len(work[y]) == 1
            chains.append(p)
    assert not any(work)
    return chains, peel


def decomposition(s, h, v, chains, peel):
    # Root is empty. Each pair has a parent index and a set of vertices.
    bags = [(None, set())]
    anchor = {}

    def add(parent, vertices):
        i = len(bags)
        bags.append((parent, set(vertices)))
        for a in bags[i][1]:
            anchor[a] = i
        return i

    def row(i):
        return set(v[i*s:(i+1)*s])

    def attach(i, parent):
        add(parent, row(i) | set(h[i*s:(i+1)*s]))

    if s == 2:  # The underlying simple graph is an eight-cycle.
        cycle = [v[0], h[0], h[1], v[1], v[3], h[3], h[2], v[2]]
        t = 0
        for x, y in zip(cycle[1:], cycle[2:]):
            t = add(t, {cycle[0], x, y})
    else:
        t = add(0, row(0))
        attach(0, t)
        if s >= 3:
            live = row(0) | row(1)
            t = add(t, live)
            attach(1, t)
            for i in range(1, s-1):
                for j in range(s):
                    live.add(v[(i+1)*s+j])
                    t = add(t, live)
                    live.remove(v[i*s+j])
                t = add(t, live)
                attach(i+1, t)
    base = list(bags)
    for path in chains:
        a, b = path[0], path[-1]
        t = next(i for i, (_, bag) in enumerate(base) if {a, b} <= bag)
        for j in range(len(path)-2, 0, -1):
            t = add(t, {a, path[j], path[j+1]})
    for x, y in reversed(peel):
        if y is None:
            add(0, {x})
        else:
            add(anchor[y], {x, y})
    return bags


def verify(graph, bags, good):
    # A vertex contributes at each component top iff it is absent at the parent.
    # Each component of its occurrences has exactly one top in a rooted tree.
    forgets, introductions = Counter(), Counter()
    uncovered = {edge(a, b) for a, row in enumerate(graph) for b in row}
    children = Counter()
    assert bags[0] == (None, set())
    for i, (p, bag) in enumerate(bags[1:], 1):
        assert 0 <= p < i
        children[p] += 1
        forgets.update(bag - bags[p][1])
        introductions.update(bags[p][1] - bag)
        for a in bag:
            for b in graph[a] & bag:
                uncovered.discard(edge(a, b))
    for i, (_, bag) in enumerate(bags):
        if not children[i]:  # extend by an empty leaf
            introductions.update(bag)
    assert not uncovered and forgets == Counter(range(len(graph)))
    assert 2 * sum(forgets[x] for x in good) == len(graph)
    return max(len(bag) for _, bag in bags)-1, introductions.total()


def test(s):
    # Restricted alphabets for finite tests only. The proof uses one fixed alphabet.
    letters, check = catalogue((s,))
    xs = letters[s]
    alphabet = list(dict.fromkeys(xs))
    k = 10 + len(alphabet)
    right, up = positions(s)
    g, cells = make([alphabet.index(x) for x in xs], right, up, k, seed=71+s)
    _, weak = reader(g, k)
    h, v = zip(*(weak(root).hubs for root, _, _ in cells))
    # Shorten the unique corner tail. Reuse the disconnected last vertex as isolate.
    cut = cells[0][1][-1]
    g[g[cut].pop()].remove(cut)
    assert len(g) == 2 * size(k) * s*s
    good = {x for _, tail, _ in cells for x in tail}
    if s <= 3:
        assert voters(g, alphabet, check, 1) == good
    chains, peel = paths(g, set(h) | set(v))
    expected = Counter(edge(h[i], h[right[i]]) for i in range(s*s))
    expected.update(edge(v[i], v[up[i]]) for i in range(s*s))
    expected.update(edge(a, b) for a, b in zip(h, v))
    assert Counter(edge(p[0], p[-1]) for p in chains) == expected
    bags = decomposition(s, h, v, chains, peel)
    width, intros = verify(g, bags, good)
    assert width == (2 if s <= 2 else 2*s)
    assert intros > len(g)
    print(s, len(g), len(chains), width, intros)


if __name__ == "__main__":
    print("side vertices=forgets chains bag_width introductions")
    for side in (1, 2, 3, 4, 5, 7):
        test(side)
