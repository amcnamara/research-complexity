"""Check the finite walk data against literal per-root refinement on small graphs."""
from collections import Counter, defaultdict
from random import Random

from assembly import graphs


def edge(u, v):
    return min(u, v), max(u, v)


def inverse(word):
    return tuple((j, i) for i, j in reversed(word))


def record(adj, depth, selected):
    """Enumerate valid words. Endpoints here are used for testing the encoder only."""
    n = len(adj)
    paths = [{(): (v,)} for v in range(n)]
    flags = [{()} for _ in adj]
    internal = 0
    for length in range(1, depth+1):
        for v, table in enumerate(paths):
            for w, path in list(table.items()):
                if len(w) != length-1:
                    continue
                for i, u in enumerate(adj[path[-1]]):
                    j = adj[u].index(path[-1])
                    word = w + ((i, j),)
                    trace = path + (u,)
                    table[word] = trace
                    back = length == 2 and word == inverse(word)
                    cycle = (length >= 3 and u == v and len(set(path)) == length and
                             all(edge(a, b) in selected for a, b in zip(path, trace[1:])))
                    split = any(word[a:b] in flags[path[a]] and word[:a]+word[b:] in flags[v]
                                for a in range(length) for b in range(a+1, length+1)
                                if b-a < length)
                    if back or cycle or split:
                        flags[v].add(word)
                        assert v == u
                        internal += int(split and not back and not cycle)
    return [list(p) for p in paths], flags, internal


def by_walks(words, flags, t):
    # Only words, child incidence and return flags, even for deduplication.
    children = defaultdict(list)
    for w in words:
        if w:
            children[w[:-1]].append(w)

    def typ(w, left, marked):
        return (marked and w in flags,
                tuple(sorted(typ(z, left-1, marked) for z in children[w])) if left else ())

    off = typ((), t, False)
    delta = Counter()
    seen = []
    for w in words:
        if len(w) <= t and not any(w + inverse(z) in flags for z in seen):
            seen.append(w)
            delta[typ(w, t, False)] -= 1
            delta[typ(w, t, True)] += 1
    return off, delta


def literal(adj, r, t):
    colors = [(u == r, ()) for u in range(len(adj))]
    for _ in range(t):
        colors = [(u == r, tuple(sorted(colors[w] for w in nb))) for u, nb in enumerate(adj)]
    return Counter(colors)


def compare(adj, t, rng):
    g = [list(nb) for nb in adj]
    for nb in g:
        rng.shuffle(nb)
    edges = {edge(v, u) for v, nb in enumerate(g) for u in nb}
    words, flags, splits = record(g, 2*t, edges)
    answers = [by_walks(w, f, t) for w, f in zip(words, flags)]
    base = Counter(off for off, _ in answers)
    assert base == literal(g, None, t)
    for r, (_, delta) in enumerate(answers):
        guess = base.copy()
        guess.update(delta)
        assert guess == literal(g, r, t)
    return splits


def examples():
    rng = Random(482)
    graphs_seen = roots = splits = 0
    for n in range(1, 6):
        for g, _ in graphs(n):
            graphs_seen += 1
            roots += n
            splits += compare(g, 2, rng)
    print("depth 4", graphs_seen, "graphs", roots, "roots", splits, "composite returns")
    # Lollipop and two triangles joined by one edge. The bridge belongs
    # to no simple cycle. A return around a triangle can cross it twice.
    g = [[1, 2, 3], [0, 2], [1, 0], [0, 4, 5], [3, 5], [4, 3]]
    all_edges = {edge(v, u) for v, nb in enumerate(g) for u in nb}
    words, full, _ = record(g, 6, all_edges)
    _, cut, _ = record(g, 6, all_edges-{(0, 3)})
    _, lost, _ = record(g, 6, all_edges-{(3, 4)})
    assert full == cut and full != lost
    trip = ((2, 0), (1, 0), (1, 0), (1, 2), (0, 2))
    assert trip in words[0] and trip in cut[0] and trip not in lost[0]
    for _ in range(12):
        n = rng.randrange(6, 15)
        adj = [set() for _ in range(n)]
        for _ in range(3*n):
            i, j = rng.sample(range(n), 2)
            if max(len(adj[i]), len(adj[j])) < 3:
                adj[i].add(j)
                adj[j].add(i)
        assert compare(adj, 3, rng) > 0
    print("depth 6 bridge deletion, broken cycle and 12 seeded comparisons passed")


if __name__ == "__main__":
    examples()
