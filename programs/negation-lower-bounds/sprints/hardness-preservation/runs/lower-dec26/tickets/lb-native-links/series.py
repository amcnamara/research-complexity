"""Tiny truth tables and observation laws for series.md. Standard library."""
from collections import Counter
from itertools import combinations, permutations, product


def layers(t):
    states = [[0]] + [[2*i-1, 2*i] for i in range(1, t)] + [[2*t-1]]
    arcs = [(i, j-1, step, a ^ b) for step in range(t)
            for a, i in enumerate(states[step])
            for b, j in enumerate(states[step+1])]
    self_pairs = [(i, i-1, None, None) for i in range(1, 2*t-1)]
    return arcs + self_pairs


def projection():
    # The small t=2 instance uses two row alternatives per row, p=2.
    # Enumerate perfect matching terms independently on the extended graph.
    host = layers(2)
    edges = {}
    for e, (i, j, _, _) in enumerate(host):
        edges[i, 3+e] = 3*e
        edges[3+e, j] = 3*e+1
        edges[3+e, 3+e] = 3*e+2
    pm = set()
    for perm in permutations(range(9)):
        if all((i, j) in edges for i, j in enumerate(perm)):
            pm.add(sum(1 << edges[i, j] for i, j in enumerate(perm)))
    # At k=6 and v=12 use three fillers and six row vertices.
    labels = {}
    for e, (i, j, _, _) in enumerate(host):
        other, = [f for f, (row, *_) in enumerate(host) if row == i and f != e]
        for c, bit in enumerate((3*e, 3*e+1, 3*other+2)):
            labels[e, 6+c] = 1 << bit
        for f in range(e):
            if host[f][0] != i and host[f][1] != j:
                labels[f, e] = 0
    for pair in combinations(range(6, 9), 2):
        labels[pair] = 0
    clique = set()
    for vertices in combinations(range(12), 6):
        flags = 0
        for pair in combinations(vertices, 2):
            if pair not in labels:
                break
            flags |= labels[pair]
        else:
            clique.add(flags)
    assert pm == clique and len(pm) == 2
    assert all(any(term >> i & 1 for term in pm) for i in range(18))
    for x in range(1 << 18):
        assert any(x & a == a for a in pm) == any(x & a == a for a in clique)
    print("series native words", 1 << 18, "matching and clique terms", len(pm))


def choices(t):
    host = layers(t)
    h = 2*t-1
    assert len(host) == 6*t-6
    assert all(2 <= sum(e[side] == r for e in host) <= 3
               for side in (0, 1) for r in range(h))
    opts = [[i for i, e in enumerate(host) if e[0] == r] for r in range(h)]
    pm = [set(term) for term in product(*opts) if len({host[i][1] for i in term}) == h]
    assert set.union(*pm) == set(range(len(host))) and not set.intersection(*pm)
    for u in product((0, 1), repeat=t):
        bad = {e for e, (_, _, i, v) in enumerate(host) if i is not None and u[i] != v}
        assert len(bad) == 2*t-2
        assert any(term.isdisjoint(bad) for term in pm) == (sum(u) % 2 == 0)
    print("steps", t, "base terms", len(pm), "switch words", 1 << t)


def observations(t, p, max_read):
    arcs = [(i, v) for _, _, i, v in layers(t) if i is not None]
    laws = [[], []]
    for u in product((0, 1), repeat=t):
        bad = [e for e, (i, v) in enumerate(arcs) if u[i] != v]
        for holes in product(range(p), repeat=len(bad)):
            erased = sum(1 << (p*e+j) for e, j in zip(bad, holes))
            laws[sum(u) % 2].append(erased)
    count = equal = strict = 0
    assert len(laws[0]) == len(laws[1])
    for read in range(max_read+1):
        for obs in combinations(range(p*len(arcs)), read):
            mask = sum(1 << i for i in obs)
            even, odd = [Counter(x & mask for x in law) for law in laws]
            diff = sum((even-odd).values())
            assert diff * (p*t)**t <= len(laws[0]) * read**t
            count += 1
            equal += diff == 0
            strict += diff * (p*t)**t < len(laws[0]) * read**t
    print("steps", t, "p", p, "observation sets", count, "zero gaps", equal, "strict", strict)


if __name__ == "__main__":
    projection()
    for steps in range(2, 7):
        choices(steps)
    observations(2, 3, 6)
    observations(3, 2, 5)
