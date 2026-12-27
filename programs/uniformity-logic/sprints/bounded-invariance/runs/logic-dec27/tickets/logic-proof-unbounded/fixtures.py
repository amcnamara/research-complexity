"""Construct and check the two finite graph families from updates.md."""
from itertools import combinations, product
from random import Random


def edge(g, x, y):
    assert x != y
    g[x].add(y)
    g[y].add(x)


def layout(data, roles):
    # Every data point is keyed by its role followed by its local address.
    lengths = list(range(3, len(roles)+5))
    g = {x: set(ys) for x, ys in data.items()}
    g["center"] = set()
    for length in lengths:
        prior = "center"
        for i in range(1, length+1):
            point = ("arm", length, i)
            g[point] = set()
            edge(g, point, prior)
            prior = point
    for x in data:
        edge(g, x, ("arm", roles.index(x[0])+3, 1))
    labels = list(range(len(g)))
    Random(73).shuffle(labels)
    rename = dict(zip(g, labels))
    graph = {rename[x]: {rename[y] for y in ns} for x, ns in g.items()}
    assert all(x not in ns and all(x in graph[y] for y in ns) for x, ns in graph.items())
    return graph, rename


def layers(g, x):
    old = set()
    frontier = {x}
    result = []
    while frontier:
        old.update(frontier)
        result.append(frontier)
        frontier = {z for y in frontier for z in g[y]} - old
    assert len(old) == len(g)
    return result + [set()]


def unique(points):
    assert len(points) == 1
    return next(iter(points))


def parse(graph, start, roles):
    guide = len(roles)+3
    dist = layers(graph, start)
    assert len(dist)-2 <= 2*guide+1
    far = layers(graph, unique(dist[-2]))
    center = unique(far[guide+1] if len(far[guide+1]) == 1 else far[guide])
    d = layers(graph, center)
    used = {center}
    expected = {center: set()}
    first = []
    for length in range(3, guide+2):
        v = unique({x for x in d[length] if not graph[x] & d[length+1]})
        for step in range(length, 0, -1):
            assert v not in used
            used.add(v)
            prev = unique(graph[v] & d[step-1])
            expected.setdefault(v, set())
            expected.setdefault(prev, set())
            edge(expected, prev, v)
            if step == 1:
                first.append(v)
            v = prev
    assert all(graph[x] & used == expected[x] for x in used)
    result = {s: set() for s in roles}
    for v in set(graph)-used:
        assert v in d[2]
        marker = unique(graph[v] & used)
        index = first.index(marker)
        assert index < len(roles)
        result[roles[index]].add(v)
    return result


def recover(data, roles):
    graph, lab = layout(data, roles)
    intended = {s: {lab[x] for x in data if x[0] == s} for s in roles}
    for start in graph:
        assert parse(graph, start, roles) == intended
    return graph, lab, intended


def owners(g, roles, r):
    return {b for b in roles if r in g[b]}


def capped(r):
    indices = range(r)
    roles = ["I", "M", "P"] + [f"A{j}" for j in range(r+1)] + [f"B{j}" for j in indices]
    g = {(tag, i): set() for tag in roles[:3] for i in indices}
    for i in indices:
        edge(g, ("I", i), ("M", i))
    for top in range(r, -1, -1):
        for members in combinations(indices, top):
            a = (f"A{top}", members)
            g[a] = set()
            for i in members:
                edge(g, a, ("M", i))
            for i in set(indices)-set(members):
                after = tuple(sorted((*members, i)))
                b = (f"B{top}", members, i)
                g[b] = set()
                edge(g, b, ("I", i))
                edge(g, b, a)
                edge(g, b, (f"A{top+1}", after))
                for h in after:
                    edge(g, b, ("M", h))
    # Generators of the symmetric action on selectors and on padding.
    for i in range(r-1):
        for pad in (True, False):
            def swap(x):
                if (x[0] == "P") != pad:
                    return x
                def f(j):
                    return {i: i+1, i+1: i}.get(j, j)
                if x[0] in ("I", "P", "M"):
                    return x[0], f(x[1])
                return (x[0], tuple(sorted(map(f, x[1]))), *map(f, x[2:]))
            assert all(g[swap(x)] == set(map(swap, g[x])) for x in g)
    graph, lab, parts = recover(g, roles)

    def good(x):
        if x not in parts["I"]:
            return False
        marked = graph[x] & parts["M"]
        def bit(v):
            return bool(graph[v] & marked)
        if not parts["A0"] or any(map(bit, parts["A0"])) or not all(map(bit, parts[f"A{r}"])):
            return False
        for j in indices:
            a, b, c = (parts[s] for s in (f"A{j}", f"B{j}", f"A{j+1}"))
            mine = owners(graph, b, x)
            if any(not bit(v) or graph[v] & parts["I"] != {x} for v in mine):
                return False
            if any(not bit(v) and not graph[v] & mine for v in a):
                return False
            for t in b:
                if not graph[t] & c:
                    return False
                if any(bit(t) != bit(v) for v in graph[t] & c):
                    return False
                if t not in mine and any(bit(t) != bit(v) for v in graph[t] & a):
                    return False
        return True

    assert {x for x in graph if good(x)} == parts["I"]
    if r >= 2:
        edge(graph, lab["B0", (), 0], lab["I", 1])
        assert all(not good(lab["I", i]) for i in range(2))
    return len(graph)

def digits(r, k):
    roles = ["I", "A", "B", "C", "P", *(f"M{h}" for h in range(r))]
    words = list(product(range(2**r), repeat=k))
    g = {("I", i): set() for i in range(k)}
    for i, h in product(range(k), range(r)):
        g[f"M{h}", i] = set()
        edge(g, (f"M{h}", i), ("I", i))
    for w in words:
        for role in ("A", "C"):
            g[role, w] = set()
        edge(g, ("A", w), ("C", w))
    for w in words:
        for i in range(k):
            b = ("B", w, i)
            g[b] = set()
            edge(g, b, ("I", i))
            edge(g, b, ("C", w))
            for v in range(2**r):
                edge(g, b, ("A", w[:i]+(v,)+w[i+1:]))
    for x in g:
        if x[0] in ("A", "B", "C"):
            for i, h in product(range(k), range(r)):
                if x[1][i] >> h & 1:
                    edge(g, x, (f"M{h}", i))
    graph, lab, parts = recover(g, roles)
    structural = 1+sum(range(3, len(roles)+5))
    assert len(graph) == structural+(r+1)*k+(k+2)*2**(r*k)
    a, b, c = (parts[s] for s in ("A", "B", "C"))

    def read(x, y):
        return sum(1 << h for h in range(r) if graph[x] & parts[f"M{h}"] & graph[y])

    def good(x):
        if x not in parts["I"] or not a:
            return False
        mine = graph[x] & b
        if any(graph[t] & parts["I"] != {x} for t in mine):
            return False
        for y in a:
            if len({read(x, t) for t in graph[y] & mine}) != 2**r:
                return False
        for u, targets, need in ((b, c, True), (c, a, True), (b-mine, a, False)):
            for y in u:
                if need and not graph[y] & targets:
                    return False
                if any(read(x, t) != read(x, y) for t in graph[y] & targets):
                    return False
        return True

    assert {x for x in graph if good(x)} == parts["I"]
    assert {tuple(read(lab["I", i], x) for i in range(k)) for x in a} == set(words)
    # Uncoupling one C point from the first digit must break exactly that view.
    y = lab["C", (1,)+(0,)*(k-1)]
    z = lab["M0", 0]
    graph[y].remove(z)
    graph[z].remove(y)
    assert {x for x in parts["I"] if not good(x)} == {lab["I", 0]}
    edge(graph, y, z)
    if k >= 2:
        # A new A-B incidence changes a coordinate other than the owner's.
        u = lab["A", (0,)*k]
        t = lab["B", (0, 1)+(0,)*(k-2), 0]
        assert t not in graph[u]
        edge(graph, u, t)
        assert {x for x in parts["I"] if not good(x)} == {lab["I", 1]}
    return len(graph)


def spikes():
    # Test only the coding and inequalities. No simulation of unbounded machines.
    for e in range(1, 21):
        for t in range(1, 65):
            m = 2**e*(2*t+1)
            digit = (m & -m).bit_length()-1
            assert (digit, ((m >> digit)-1)//2) == (e, t)
            count = (m+e)//e
            assert e*(count-1) <= m < e*count
            assert m >= 6 and 2*count <= 2*(m+1)
    print("1280 exceptional length calculations")


if __name__ == "__main__":
    print("capped sizes", [capped(r) for r in range(1, 6)])
    print("digit sizes", {(r, k): digits(r, k) for r, k in
                          [(1, 1), (1, 4), (2, 2), (2, 3), (3, 2)]})
    spikes()
