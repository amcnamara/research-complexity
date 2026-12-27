"""Direct finite checks of the untagged word roles, axes and address rules.

Vertices have mnemonic labels for making mutations. The reader reconstructs
the arms, codes and levels from adjacency alone. No machine tile constraints.
"""
from collections import deque
from itertools import combinations

D, C, G, L = 7, 64, 11, 14
LENGTHS = range(3, L + 2)
CENTER = ("center",)
SHORT = {"D1", "D2", "D3"}
COPIES = ["S", "H", "V", *(f"P{i}" for i in range(C - 8))]
WORDS = ["A", "B", *COPIES, *sorted(SHORT)]
FILL = [f"f{i}" for i in range(2*C - 2 - sum(LENGTHS))]
ROLES = ["X", "Y", "M", "R", *WORDS, *FILL]
assert len(WORDS) == C and len(ROLES) <= 2**(G-1)


def join(graph, x, y):
    assert x != y
    graph[x].add(y)
    graph[y].add(x)


def cut(graph, x, y):
    graph[x].remove(y)
    graph[y].remove(x)


def drop(graph, x):
    for y in graph.pop(x):
        graph[y].remove(x)


def data(graph, key, role):
    graph[key] = set()
    for i in range(G):
        if ((2*ROLES.index(role) + 1) >> i) & 1:
            join(graph, key, ("arm", i+3, 1))


def fixture(m):
    graph = {CENTER: set()}
    for length in LENGTHS:
        prev = CENTER
        for depth in range(1, length+1):
            now = ("arm", length, depth)
            graph[now] = set()
            join(graph, prev, now)
            prev = now
    for f in FILL:
        data(graph, (f,), f)
    for i in range(m):
        data(graph, ("I", i), "XY"[i % 2])
        for r in ("R", "M"):
            data(graph, (r, i), r)
        for j in range(i+1):
            join(graph, ("I", i), ("R", j))
        join(graph, ("I", i), ("M", i))
        for w in range(2**(i+1)):
            for r in WORDS:
                if w == 0 and r in SHORT:
                    continue
                key = (r, i, w)
                data(graph, key, r)
                join(graph, key, ("M", i))
                for j in range(i+1):
                    if (w >> j) & 1:
                        join(graph, key, ("I", j))
                if r != "A":
                    join(graph, key, ("A", i, w))
            for j in range(i):
                join(graph, ("B", i, w), ("A", j, w % 2**(j+1)))
    # Build successors by integer addition on the deinterleaved coordinates.
    side = 2**(m//2)
    def address(x, t):
        return sum((((x >> j) & 1) + 2*((t >> j) & 1)) << (2*j)
                   for j in range(m//2))
    for x in range(side):
        for t in range(side):
            src = ("S", m-1, address(x, t))
            if x+1 < side:
                join(graph, src, ("H", m-1, address(x+1, t)))
            if t+1 < side:
                join(graph, src, ("V", m-1, address(x, t+1)))
    return graph


def layers(graph, start):
    dist, pending = {start: 0}, deque([start])
    while pending:
        x = pending.popleft()
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x]+1
                pending.append(y)
    out = [set() for _ in range(max(dist.values())+2)]
    for x, d in dist.items():
        out[d].add(x)
    return out


def recover(graph):
    """Test every start. Cache layers from tips and decode the common layout once."""
    cache, centers = {}, set()
    for start in graph:
        from_start = layers(graph, start)
        assert len(from_start)-2 <= 2*L+1
        tip, = from_start[-2]
        if tip not in cache:
            cache[tip] = layers(graph, tip)
        a = cache[tip]
        center, = a[L+1] if len(a[L+1]) == 1 else a[L]
        centers.add(center)
    center, = centers
    a = layers(graph, center)
    spine = {center: set()}
    ports = []
    for k in LENGTHS:
        v, = [x for x in a[k] if not graph[x] & a[k+1]]
        for d in range(k, 0, -1):
            if d == 1 and k <= G+2:
                ports.append(v)
            w, = graph[v] & a[d-1]
            spine.setdefault(v, set())
            spine.setdefault(w, set())
            join(spine, v, w)
            v = w
    assert len(spine) == 1 + sum(LENGTHS)
    body = set(graph) - set(spine)
    assert body <= a[2]
    assert all(graph[x] - body == spine[x] for x in spine)
    blocks = {r: set() for r in ROLES}
    for x in body:
        at = graph[x] - body
        assert ports[0] in at and at <= set(ports)
        code = sum(1 << i for i, p in enumerate(ports[1:]) if p in at)
        blocks[ROLES[code]].add(x)
    assert all(len(blocks[f]) == 1 for f in FILL)
    return blocks


def audit(g, blocks):
    sel = blocks["X"] | blocks["Y"]
    markers, cols = blocks["M"], blocks["R"]
    a, b = blocks["A"], blocks["B"]
    words = set().union(*(blocks[r] for r in WORDS))
    copies = words - a - b
    mask = {i: g[i] & cols for i in sel}
    good = {}

    def passes(i):
        before = {j for j in sel if mask[j] < mask[i]}
        after = {j for j in sel if mask[i] < mask[j]}
        if not mask[i] or before | after != sel - {i}:
            return False
        if len(g[i] & markers) != 1:
            return False
        mark, = g[i] & markers
        at = g[mark] & words
        if g[mark] & sel != {i} or any(g[x] & markers != {mark} for x in at):
            return False

        def reaches(x, subset):
            return any(g[u] & subset for u in g[x] & markers)

        def both(xs):
            return bool(xs & g[i]) and bool(xs - g[i])

        if not both(b & at) or any(not g[y] & a & at for y in b & at):
            return False
        for x in a:
            if reaches(x, before) and not both(g[x] & b & at):
                return False
            same = g[x] & copies
            if reaches(x, after | {i}):
                same |= g[x] & b
            if any((x in g[i]) != (y in g[i]) for y in same):
                return False
            if x in at:
                required = COPIES + (sorted(SHORT) if g[x] & sel else [])
                if any(not g[x] & blocks[r] & at for r in required):
                    return False
        if (not before and i not in blocks["X"]) or (not after and i not in blocks["Y"]):
            return False
        axis = blocks["X"] if i in blocks["X"] else blocks["Y"]
        if any(all(mask[z] <= mask[w] for w in after) for z in after & axis):
            return False
        for x in blocks["S"]:
            for r, direction in (("H", blocks["X"]), ("V", blocks["Y"])):
                flip = i in direction and before & direction <= g[x]
                expected = (x in g[i]) ^ flip
                if any((y in g[i]) != expected for y in g[x] & blocks[r]):
                    return False
                if not after and x in at:
                    if bool(g[x] & blocks[r] & at) == (direction <= g[x]):
                        return False
        good[i] = at
        return True

    ordered = sorted(filter(passes, sel), key=lambda i: len(mask[i]))
    for j, i in enumerate(ordered, 1):
        for r in WORDS:
            seen = {sum(1 << k for k, p in enumerate(ordered[:j]) if p in g[x])
                    for x in good[i] & blocks[r]}
            assert set(range(int(r in SHORT), 2**j)) <= seen
    starts = D + len(good)
    assert len(g) >= 2**starts - 1 + len(sel) - len(good)
    return set(ordered), min(starts, len(g)-starts) >= len(g).bit_length()


def run():
    for m in (2, 4):
        graph = fixture(m)
        assert len(graph) == 2**(D+m)-1
        blocks = recover(graph)
        selectors = blocks["X"] | blocks["Y"]
        assert audit(graph, blocks) == (selectors, True)
        # Knock out precisely this set of selectors without changing codes.
        for n in range(m+1):
            for absent in combinations(sorted(selectors), n):
                for i in absent:
                    cut(graph, i, ("M", i[1]))
                assert audit(graph, blocks) == (selectors-set(absent), not absent)
                for i in absent:
                    join(graph, i, ("M", i[1]))
        print(len(graph), "starts parsed,", 2**m, "passing subsets checked")

    def reject(label, expected):
        bad = fixture(4)
        if label == "merged branch":
            drop(bad, ("B", 3, 0))
            for k in range(3):
                join(bad, ("A", k, 0), ("B", 3, 1))
        elif label == "shared level":
            join(bad, ("A", 0, 0), ("M", 1))
        elif label == "missing copy":
            drop(bad, ("D1", 1, 1))
        elif label == "wrap":
            join(bad, ("S", 3, 5), ("H", 3, 0))
        elif label == "wrong carry":
            join(bad, ("S", 3, 1), ("H", 3, 0))
        elif label == "unused column":
            data(bad, ("extra",), "R")
        roles = recover(bad)
        passing, answer = audit(bad, roles)
        assert not answer
        assert selectors - passing == {("I", j) for j in expected}
        print(label, len(bad), "rejected")

    reject("merged branch", [0])
    reject("shared level", [0, 1])
    reject("missing copy", [1])
    reject("wrap", [3])
    reject("wrong carry", [2])
    reject("unused column", [])


if __name__ == "__main__":
    run()
