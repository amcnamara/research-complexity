"""Compile closed walks to local earlier-path hosts with prescribed arms."""

from collections import Counter, defaultdict
from itertools import pairwise, product
from pathlib import Path
import importlib.util

# Use the adjacent published routing primitives, with assertions enabled.
spec = importlib.util.spec_from_file_location(
    "routing_primitives", Path(__file__).resolve().parent.parent / "local-loops" / "check.py")
routing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(routing)
edge = routing.edge


def host(n, wanted):
    """Return the full data behind local-loops/check.py's universal test."""
    h = (n-1).bit_length()
    assert h and n >= 2
    stages = range(2*h + 1)
    graph = routing.Host()
    level = [[0]]
    for _ in range(2*h):
        level.append([graph.child(level[-1][0])])
    graph.chords([row[0] for row in level])
    for t in range(1, h+1):
        size, prev = 1 << t, level
        level = [[graph.child(prev[s][x % (size//2)]) for x in range(size)]
                 for s in stages]
        for s in stages:
            changes = [0]
            if s < 2*h and routing.bits(h)[s] < t:
                changes.append(1 << routing.bits(h)[s])
            for x, delta in product(range(size), changes):
                a = level[s][x]
                b = level[(s+1) % len(stages)][x ^ delta]
                graph.close([a, graph.parent[a], graph.parent[b], b])
    colors = []
    for a, b in sorted(wanted):
        for seen, pairs in colors:
            if a not in seen and b not in seen:
                pairs.append((a, b))
                seen.update((a, b))
                break
        else:
            colors.append(({a, b}, [(a, b)]))
    degree = max(Counter(x for e in wanted for x in e).values())
    assert len(colors) <= 2*degree-1
    for _, pairs in colors:
        perm = list(range(1 << h))
        for a, b in pairs:
            perm[a], perm[b] = b, a
        paths = routing.check_perm(perm)
        for a, b in pairs:
            route = [level[s][v] for s, v in enumerate(paths[a])] + [level[0][b]]
            graph.chords(route)
    assert len(graph.parent) == (2*h+1)*((2 << h)-1)
    term = level[0][:n]
    required = {edge(term[a], term[b]) for a, b in wanted}
    graph.audit(required, 3, 9+4*degree)
    # Close backwards under earlier paths. Deleting retained chords in
    # reverse order preserves connectivity, leaving a subtree of the old T.
    keep = required.copy()
    for p in reversed(graph.paths):
        if edge(p[0], p[-1]) in keep:
            keep.update(edge(i, j) for i, j in pairwise(p))
    old = sorted({v for e in keep for v in e})
    rename = {v: i for i, v in enumerate(old)}
    slim = routing.Host()
    for v in old[1:]:
        a = graph.parent[v]
        assert edge(a, v) in keep
        slim.child(rename[a])
    for p in graph.paths:
        if edge(p[0], p[-1]) in keep:
            slim.close([rename[v] for v in p])
    term = [rename[v] for v in term]
    slim.audit({edge(term[a], term[b]) for a, b in wanted}, 3, 9+4*degree)
    return slim, term


def on_arms(arms, idx, wanted):
    """Cheap direct trial. Enforce a degree limit even on failed inputs."""
    g = routing.Host()
    root = {}
    for w in sorted(arms):
        first = idx[arms[w][0]]
        prev = 0
        for k in arms[w]:
            prev = g.child(prev)
            assert idx[k] == prev
            root[prev] = first
    budget = 4*len(g.parent)
    for a, b in sorted(wanted):
        if (a, b) in g.edges:
            continue
        if root[a] == root[b]:
            route = list(range(a, b+1))
        else:
            route = list(range(a, root[a]-1, -1))+[0]+list(range(root[b], b+1))
        budget -= len(route)-1
        if budget < 0:
            return None
        g.chords(route)
    limit = max(6, len(arms)+3)
    if max(Counter(x for e in g.edges for x in e).values()) > limit:
        return None
    g.audit(wanted, 2, limit)
    return g, list(range(len(g.parent)))


class Router:
    """Each station has one turn, one predecessor and at most one successor."""

    def __init__(self, arms, turns, *, force_network=False):
        # arms[neighbor] lists step numbers in common track order.
        order = [step for nbr in sorted(arms) for step in arms[nbr]]
        assert len(set(order)) == len(order)
        assert sorted(k for pair in turns for k in pair) == sorted(order)
        idx = {x: i for i, x in enumerate(order, 1)}
        want = {edge(idx[i], idx[j]) for i, j in turns}
        for arm in arms.values():
            want.update(edge(a, b) for a, b in pairwise([0]+[idx[k] for k in arm]))
        trial = None if force_network else on_arms(arms, idx, want)
        self.graph, labels = trial or host(len(order)+1, want)
        self.hub = labels[0]
        self.station = {k: labels[idx[k]] for k in order}
        self.arms, self.turns = arms, turns
        # A wire joins slots around two incident edges in each block. For
        # arms and turns it starts or stops on an extra puncture "port".
        self.holes = [defaultdict(list) for _ in self.graph.parent]
        for a, b in sorted(self.graph.edges):
            self.holes[a][b] = []
            self.holes[b][a] = []
        self.holes[self.hub][None] = []
        self.cycles = {}
        for i, path in enumerate(self.graph.paths):
            self.cycles[i] = path
            for a, b in pairwise((*path, path[0])):
                self.wire(a, b, ('s', i))
        for nbr in sorted(arms):
            p = self.hub
            for k in arms[nbr]:
                v = self.station[k]
                self.direct(p, v, ('a', k))
                p = v
        for i, j in turns:
            self.direct(self.station[i], self.station[j], ('t', j))
        for holes in self.holes:
            for wires in holes.values():
                wires.sort()
            assert set(Counter(w for row in holes.values() for w in row).values()) <= {2}

    def wire(self, u, v, tag):
        self.holes[u][v].append(tag)
        self.holes[v][u].append(tag)

    def direct(self, u, v, tag):
        self.wire(u, v, tag)
        self.holes[u][None].append(tag)
        self.holes[v][None].append(tag)


def compile_walk(walk):
    """Drop stays. Return steps, the common edge registers and local turns."""
    if not walk or walk[0] != walk[-1]:
        raise ValueError("give a closed vertex list including the final vertex")
    steps = [(a, b) for a, b in pairwise(walk) if a != b]
    arms = defaultdict(lambda: defaultdict(list))
    turns = defaultdict(list)
    for i, (a, b) in enumerate(steps):
        arms[a][b].append(i)
        arms[b][a].append(i)
        turns[a].append(((i-1) % len(steps), i))
    return steps, dict(arms), dict(turns)
