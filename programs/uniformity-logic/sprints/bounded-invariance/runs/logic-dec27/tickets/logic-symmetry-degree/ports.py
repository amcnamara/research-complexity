"""The two-name port tests on uncoloured simple graphs of maximum degree three.

A singleton is represented by its sole vertex, and computed by one().
The encoder's cell numbers and tags are withheld from the decoder.
"""
from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import combinations, permutations
from random import Random


def need(ok):
    if not ok:
        raise ValueError("failed test")


def one(xs):
    need(len(xs) == 1)
    return next(iter(xs))


def size(k):
    return 3+8*(k+1)


def make(colors, right, up, k=12, seed=11):
    c = size(k)
    n = len(colors)
    assert all(0 <= r < k-10 for r in colors)
    assert sorted(right) == sorted(up) == list(range(n))
    labels = list(range(2*c*n))
    Random(seed).shuffle(labels)
    g = [set() for _ in labels]
    spare = iter(labels)

    def edge(a, b):
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)

    def path(a, length):
        seq = []
        for _ in range(length):
            b = next(spare)
            edge(a, b)
            seq.append(b)
            a = b
        return seq

    blocks = []
    for color in colors:
        root, h, v = next(spare), next(spare), next(spare)
        tail = path(root, c)
        tips = {}
        for hub, codes in [(root, (2, 9+color)), (h, (3, 4, 5)), (v, (6, 7, 8))]:
            for code in codes:
                arm = path(hub, k)
                edge(arm[code-1], next(spare))
                tips[code] = arm[-1]
        edge(tips[2], tips[3])
        edge(tips[9+color], tips[6])
        blocks.append((root, tail, tips))
    assert not list(spare)
    for j, (_, _, tips) in enumerate(blocks):
        edge(tips[4], blocks[right[j]][2][5])
        edge(tips[7], blocks[up[j]][2][8])
    assert all(1 <= len(row) <= 3 for row in g)
    return g, blocks


def terminal_depths(g, f, radius):
    """For each first neighbor, terminal distances on increasing-layer paths."""
    first = {v: set() for v in g[f]}
    level = {v: {v} for v in g[f]}
    seen = {f} | set(level)
    for i in range(1, radius+1):
        after = {}
        for v, sources in level.items():
            forward = g[v]-seen
            if not forward:
                for a in sources:
                    first[a].add(i)
            for w in forward:
                after.setdefault(w, set()).update(sources)
        if not after:
            break
        level = after
        seen.update(level)
    return first


@dataclass
class Block:
    points: set
    tail: list
    tips: dict
    color: int
    hubs: tuple


def reader(g, k, rule=None):
    c = size(k)

    @cache
    def port(hub):
        depths = terminal_depths(g, hub, k-1)
        codes = {}
        for v, d in depths.items():
            code = one(d)-1 if d else 0
            need(code not in codes and (not d or 2 <= code <= k-2))
            codes[code] = v
        return codes

    def move(prev, at):
        # Remove the previous singleton and every side leaf.
        return one({w for w in g[at]-{prev} if g[w]-{at}})

    def walk(hub, code, length):
        a, b = hub, port(hub)[code]
        for _ in range(length-1):
            a, b = b, move(a, b)
        return b

    @cache
    def weak(root):
        p = port(root)
        label = one(set(p)-{0, 2})
        need(9 <= label <= k-2 and set(p) == {0, 2, label})
        h, v = walk(root, 2, 2*k+1), walk(root, label, 2*k+1)
        points = {root, h, v}
        need(len(points) == 3)

        def fresh(x):
            need(x not in points)
            points.add(x)

        # All edges checked by the walk, side leaves, and exact neighbor sets.
        tail = []
        prev, at = root, p[0]
        for i in range(1, c+1):
            fresh(at)
            tail.append(at)
            if i < c:
                prev, at = at, one(g[at]-{prev})
            else:
                need(g[at] == {prev})

        tips = {}
        links = {}
        for hub, codes in [(root, (0, 2, label)), (h, (3, 4, 5)), (v, (6, 7, 8))]:
            need(set(port(hub)) == set(codes))
            for code in codes:
                if code == 0:
                    continue
                prev, at = hub, port(hub)[code]
                for j in range(1, k+1):
                    fresh(at)
                    leaves = {w for w in g[at]-{prev} if g[w] == {at}}
                    if j == code:
                        fresh(one(leaves))
                    else:
                        need(not leaves)
                    if j < k:
                        prev, at = at, move(prev, at)
                    else:
                        tips[code] = at
                        links[code] = one(g[at]-{prev})
        need(links[2] == tips[3] and links[label] == tips[6])
        need(links[3] == tips[2] and links[6] == tips[label])
        assert len(points) == 2*c
        return Block(points, tail, {i: (tips[i], links[i]) for i in (4, 5, 7, 8)}, label-9, (h, v))

    @cache
    def neighbor(root, direction):
        tip, other = weak(root).tips[direction]
        a, b = tip, other
        for _ in range(k):
            a, b = b, move(a, b)
        dest = walk(b, 3 if direction < 6 else 6, 2*k+1)
        reverse = {4: 5, 5: 4, 7: 8, 8: 7}[direction]
        need(weak(dest).hubs[int(direction > 6)] == b)
        need(weak(dest).tips[reverse] == (other, tip))
        return dest

    @cache
    def strong(root):
        return {i: neighbor(root, i) for i in (4, 5, 7, 8)}

    @cache
    def checks(root):
        step = strong(root)
        # Commuting permutations with the requested local colour rule.
        need(strong(step[4])[7] == strong(step[7])[4])
        for i in step.values():
            strong(i)
        strong(strong(step[4])[7])
        color = weak(root).color
        if rule is None:
            need(all(weak(i).color == color for i in step.values()))
        else:
            rule(color, *(weak(step[i]).color for i in (5, 4, 8, 7)))
        return weak(root)

    def read(f):
        try:
            ds = terminal_depths(g, f, c+k)
            prev, at = f, one({a for a in ds if len(ds[a]) >= 2})
            i = 1
            while i < c and len(g[at]-{prev}) == 1:
                prev, at = at, one(g[at]-{prev})
                i += 1
            need(checks(at).tail[i-1] == f)
            return at
        except (KeyError, ValueError):
            return None

    return read, weak


def check(g, expect=None, k=12, quick=False):
    read, weak = reader(g, k)
    # Optional necessary condition for the bulk mutations only. Every true
    # start must lie on a c-edge leaf chain ending at a degree-three junction.
    candidates = range(len(g))
    if quick:
        candidates = set()
        for f, ns in enumerate(g):
            if len(ns) != 1:
                continue
            chain = [f]
            prev, at = f, one(ns)
            while len(chain) < size(k) and len(g[at]) == 2:
                chain.append(at)
                prev, at = at, one(g[at]-{prev})
            if len(chain) == size(k) and len(g[at]) == 3:
                # The distal endpoint recognizes this root whenever any
                # tail position can pass. Still check all starts if it does.
                if read(f) == at:
                    candidates.update(chain)
    hits = {}
    for f in candidates:
        root = read(f)
        if root is not None:
            hits[f] = root
    taken = set()
    for root in set(hits.values()):
        block = weak(root)
        assert not taken & block.points
        taken.update(block.points)
        assert all(f in block.tail for f in hits if hits[f] == root)
    assert 2*len(hits) <= len(taken) <= len(g)
    if expect is not None:
        assert hits == expect, (len(hits), len(expect))
    return len(hits)


def examples():
    graphs = starts = ok = 0
    for n in range(1, 4):
        for h in permutations(range(n)):
            for v in permutations(range(n)):
                for colors in ([0]*n, [1]+[0]*(n-1)):
                    g, blocks = make(colors, h, v, seed=graphs)
                    hi = lambda j: h.index(j)
                    vi = lambda j: v.index(j)
                    expected = {
                        f: root for i, (root, tail, _) in enumerate(blocks)
                        if v[h[i]] == h[v[i]] and
                        all(colors[i] == colors[j] for j in (h[i], v[i], hi(i), vi(i)))
                        for f in tail
                    }
                    hit = check(g, expected)
                    ok += 2*hit == len(g)
                    graphs += 1
                    starts += len(g)
    print("pointed graphs", graphs, "starts", starts, "balanced", ok)
    # Additional labels include the longest legal offset for each k.
    for k in (11, 15, 23):
        g, blocks = make([k-11]*4, [1, 0, 3, 2], [2, 3, 0, 1], k=k)
        check(g, {f: root for root, tail, _ in blocks for f in tail}, k)
    print("four-cell grids at k = 11, 15, 23 passed")


def perturb():
    k = 12
    g, blocks = make([0], [0], [0], k)
    # Compare all deletions and every allowed insertion. A balanced
    # one-cell graph must have exactly the original edge count.
    candidates = Counter()
    for a, b in combinations(range(len(g)), 2):
        deletion = b in g[a]
        if not deletion and max(len(g[a]), len(g[b])) >= 3:
            continue
        g[a] ^= {b}
        g[b] ^= {a}
        hits = check(g, quick=True)
        assert hits == 0
        candidates["deleted" if deletion else "added"] += 1
        if deletion or candidates["added"] % 101 == 1:
            assert check(g) == hits
        g[a] ^= {b}
        g[b] ^= {a}
    print("one-cell single-edge tests", dict(candidates))
    # A detached invalid component cannot be hidden by one good component.
    assert check(g+[set()]) == size(k)
    n = len(g)
    assert check(g+[{n+1, n+2}, {n, n+2}, {n, n+1}]) == size(k)
    # Disconnect an entire half, reverse a join, or share a tip.
    g, blocks = make([0, 0], [1, 0], [0, 1])
    p, q = [block[2] for block in blocks]
    edges = [(p[4], q[5]), (p[5], q[4])]
    for a, b in edges:
        g[a].remove(b)
        g[b].remove(a)
    assert check(g) == 0
    for a, b in [(p[4], q[4]), (p[5], q[5])]:
        g[a].add(b)
        g[b].add(a)
    assert check(g) == 0
    g, blocks = make([0, 0, 0], [1, 0, 2], [0, 1, 2])
    p, q, r = [block[2] for block in blocks]
    g[p[4]].add(r[5])
    g[r[5]].add(p[4])
    assert check(g) == 0
    print("isolates, extra cycle, cut, reversed and shared tips rejected")


if __name__ == "__main__":
    examples()
    perturb()
