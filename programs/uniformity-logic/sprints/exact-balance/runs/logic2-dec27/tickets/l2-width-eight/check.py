"""Direct uncoloured four-ball checks. Python 3, standard library, assertions on."""

from collections import Counter
from functools import lru_cache
from itertools import permutations

C, P, F, L, S = "centre", "port", "fork", "leaf", "stem"


def connect(g, a, b):
    assert a != b and b not in g[a] and a not in g[b]
    g[a].add(b)
    g[b].add(a)


def fresh(g, *neighbours):
    v = len(g)
    g.append(set())
    for w in neighbours:
        connect(g, v, w)
    return v


def fork(g, v):
    a = fresh(g, v)
    fresh(g, a)
    fresh(g, a)


def chain(height, top=3):
    """The construction list is kept only for preparing adverse inputs."""
    g = []
    first = [fresh(g) for _ in range(top)]
    for x in first:
        fork(g, x)
    rows = [(first, [])]
    for i in range(height + 1):
        centres, ports = rows[-1]
        for x in centres:
            ports.extend((fresh(g, x), fresh(g, x)))
        for j in range(0, len(ports), 2):
            d = fresh(g, ports[j-1], ports[j])
            for _ in range(i % 3):
                d = fresh(g, d)
        if i == height:
            for p in ports:
                fork(g, p)
        else:
            rows.append(([fresh(g, p) for p in ports], []))
    return g, rows


def observation(g, root):
    layers = [{root}]
    vertices = {root}
    for _ in range(4):
        layers.append(set().union(*(g[u] for u in layers[-1])) - vertices)
        vertices.update(layers[-1])
    # Reindexing does not provide the decoder with construction lists or distances.
    pos = {x: i for i, x in enumerate(sorted(vertices))}
    degree = [len(g[x]) for x in pos]
    adj = [set() for _ in pos]
    for x in vertices - layers[4]:
        for y in g[x]:
            adj[pos[x]].add(pos[y])
            adj[pos[y]].add(pos[x])
    return pos[root], degree, adj


class Invalid(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Invalid(reason)


def decode(r, degree, adj):
    """Only the root and the retained data are available to this predicate."""
    def ns(v):
        # Refuse to use a partial incidence list, even deep inside a test.
        assert degree[v] == len(adj[v])
        return adj[v]

    def nleaf(v):
        return sum(degree[x] == 1 for x in ns(v))

    def plain_core(v):
        return degree[v] >= 2 and degree[v] - nleaf(v) >= 2

    def stem(v):
        return degree[v] == 2 and nleaf(v) == 1

    @lru_cache(None)
    def spacer(v):
        if not plain_core(v):
            return None
        if degree[v] == 2:
            return 0
        if nleaf(v):
            need(not any(stem(w) for w in ns(v)), "two spacer labels")
            return 1
        if any(stem(w) for w in ns(v)):
            return 2
        return None

    @lru_cache(None)
    def role(v):
        if degree[v] == 1:
            return L
        need(degree[v] >= 2 and nleaf(v) < degree[v], "bad fringe")
        if not plain_core(v):
            return S if degree[v] == 2 else F
        if spacer(v) is not None:
            return spacer(v)
        count = sum(spacer(w) is not None for w in ns(v))
        need(count <= 1, "multiple spacers")
        return P if count else C

    def centre(ports, has_fork):
        if has_fork:
            need(len(ports) == 2 and all(j == 0 for j in ports.values()), "top")
            return set(ports)
        for j in range(3):
            if sorted(ports.values()) == sorted([j, j, (j-1) % 3]):
                return {p for p in ports if ports[p] == j}
        raise Invalid("pattern")

    def signature(v):
        key = (degree[v], nleaf(v), sum(degree[w] == 2 for w in ns(v)))
        table = {(3, 0, 0): C, (2, 0, 0): 0, (3, 1, 0): 1,
                 (3, 0, 1): 2, (3, 2, 0): F}
        need(key in table, "port neighbour signature")
        return table[key]

    def local_phase(p):
        ds = [signature(v) for v in ns(p) if isinstance(signature(v), int)]
        need(len(ds) == 1, "port phase")
        return ds[0]

    def outgoing(c):
        ps = {p: local_phase(p) for p in ns(c) if nleaf(p) == 0}
        return centre(ps, len(ps) != len(ns(c)))

    def terminal(p):
        return any(signature(v) == F for v in ns(p))

    def octagon(p, x, q, u, j):
        # Walk both ways to the last layer. It may be missing lateral edges.
        for y in ns(q) - {u}:
            if signature(y) != C:
                continue
            for a in ns(x) - {p}:
                for d in ns(a) - {x}:
                    if signature(d) != (j+1) % 3:
                        continue
                    for b in ns(d) & ns(y):
                        if len({p, x, a, d, b, y, q, u}) == 8:
                            return True
        return False

    k = role(r)
    if k == L:
        need(all(degree[w] >= 2 for w in ns(r)), "paired leaves")
        return 0
    if k in (F, S):
        need(sum(plain_core(w) for w in ns(r)) == 1, "auxiliary")
        return 0
    kinds = {w: role(w) for w in ns(r)}
    bag = Counter(kinds.values())
    if isinstance(k, int):
        need(bag == Counter([P, P] + ([], [L], [S])[k]), "spacer neighbours")
        return 0
    if k == C:
        need(bag in (Counter([P, P, P]), Counter([P, P, F])), "centre neighbours")
        phases = {}
        for p in ns(r):
            if kinds[p] == P:
                vals = [spacer(d) for d in ns(p) if spacer(d) is not None]
                need(len(vals) == 1, "phase at centre")
                phases[p] = vals[0]
        centre(phases, F in bag)
        return int(F in bag)

    need(k == P, "unparsed role")
    ds = [d for d in ns(r) if isinstance(kinds[d], int)]
    need(len(ds) == 1, "spacer missing")
    d = ds[0]
    j = kinds[d]
    need(bag in (Counter([j, C, C]), Counter([j, C, F])), "port neighbours")
    cs = {w for w in ns(r) if kinds[w] == C}
    owners = {c for c in cs if r in outgoing(c)}
    need(len(owners) == 1, "owner")
    c, = owners
    sib = outgoing(c) - {r}
    other = {v for v in ns(d) - {r} if plain_core(v)}
    need(len(sib) == len(other) == 1 and sib != other, "mates")
    for u, pair in ((c, sib), (d, other)):
        q, = pair
        need(terminal(q) == terminal(r), "terminal")
        if F not in bag:
            x, = cs - owners
            need(octagon(r, x, q, u, j), "octagon")
    return 0


def scores(g):
    assert all(len(ns) <= 3 and v not in ns and all(v in g[w] for w in ns)
               for v, ns in enumerate(g))
    errors = Counter()
    tops = set()
    for r in range(len(g)):
        try:
            if decode(*observation(g, r)):
                tops.add(r)
        except Invalid as exc:
            errors[str(exc)] += 1
    return errors, tops


def switch(g, a, b, x, y):
    h = [set(ns) for ns in g]
    for p, c in ((a, x), (b, y)):
        h[p].remove(c)
        h[c].remove(p)
    connect(h, a, y)
    connect(h, b, x)
    return h


def ordinary(g, r, tables):
    """Exact unary support sequence for the two-name game, with shared codes."""
    values = [int(x == r) for x in range(len(g))]
    levels = []
    for table in tables:
        counts = Counter(values)
        updated = []
        for x, ns in enumerate(g):
            seen = Counter(values[v] for v in ns)
            far = frozenset(v for v in counts if counts[v] > seen[v] + (values[x] == v))
            key = (values[x], frozenset(seen), far)
            updated.append(table.setdefault(key, len(table)))
        levels.append(frozenset(updated))
        values = updated
    return levels


def compare(g, h):
    differing = [set() for _ in range(4)]
    for r in range(len(g)):
        books = [{} for _ in differing]
        for i, (a, b) in enumerate(zip(ordinary(g, r, books), ordinary(h, r, books))):
            if a != b:
                differing[i].add(r)
    return list(map(len, differing))

def layers(g, r):
    seen = last = {r}
    for _ in range(4):
        last = set().union(*(g[x] for x in last)) - seen
        seen = seen | last
        yield last


def votes(g, r):
    _, b, c, d = layers(g, r)
    spare = {x for x in c if g[x] - b}
    return (bool(spare) and any(spare <= g[x] for x in b),
            any(g[x] & c for x in c),
            any(c <= g[x] for x in d),
            any(g[x] <= c for x in d))


def induced_three(g, r):
    """On our small two-row controls the induced three-ball is a tree."""
    visited = set()

    def descend(x, prev, depth):
        assert x not in visited
        visited.add(x)
        kids = g[x] - {prev} if depth else set()
        return len(g[x]), tuple(sorted(descend(y, x, depth-1) for y in kids))

    key = descend(r, None, 3)
    assert sum(len(g[x] & visited) for x in visited) == 2*(len(visited)-1)
    return key


def contacts(g, rows):
    cut = {frozenset((u, v)) for i, (_, ports) in enumerate(rows[:-1])
           if i % 3 == 1 for u, v in zip(ports, rows[i+1][0])}
    total = crossed = 0
    for root in range(len(g)):
        a, b, c, d = layers(g, root)
        for y in d:
            src = g[y] & c
            if len(src) < 2:
                continue
            assert len(src) == 2
            total += 1
            edges = set()
            for v in src:
                u, = g[v] & b
                w, = g[u] & a
                path = [root, w, u, v, y]
                edges.update(frozenset(e) for e in zip(path, path[1:]))
            assert len(edges) == 8
            if edges & cut:
                crossed += 1
                assert len(edges & cut) == 2 and len(g[y]) == 3
                active = {x for x in a if len(g[x]) > 1}
                forward = {x for x in b if g[x] - a}
                assert all(active - g[x] for x in forward)
                spare = {v for v in c if g[v] - b}
                assert len(spare) >= 3 and src <= spare
                for v in spare:
                    assert g[v] & forward and forward - g[v]
    assert total == 8*sum(len(ps) for _, ps in rows[:-1])
    assert crossed == 8*len(cut)
    return total, crossed


def all_chains():
    for s in range(7):
        g, rows = chain(s)
        expected = 9 + sum((4+i % 3)*3*2**i for i in range(s+1)) + 18*2**s
        assert len(g) == expected and scores(g) == (Counter(), set(rows[0][0]))
        print("chain", s, len(g), "contacts", contacts(g, rows))
    for start in (2, 4, 5):
        g, rows = chain(2, start)
        assert scores(g) == (Counter(), set(rows[0][0]))
        assert len(rows[0][0]) != 3
    g, rows = chain(1)
    doubled = g + [{v+len(g) for v in ns} for ns in g]
    errors, tops = scores(doubled)
    assert not errors and len(tops) == 6

    upper = rows[0][1]
    lower = rows[1][0]
    good = 0
    for perm in permutations(range(6)):
        h = [set(ns) for ns in g]
        for p, c in zip(upper, lower):
            h[p].remove(c)
            h[c].remove(p)
        for p, i in zip(upper, perm):
            connect(h, p, lower[i])
        errors, tops = scores(h)
        assert tops == set(rows[0][0]) and set(errors) <= {"octagon"}
        accepted = not errors
        assert accepted == any(all(perm[i] == (perm[0]+step*i) % 6 for i in range(6))
                               for step in (-1, 1))
        good += accepted
    assert good == 12
    print("child bijections accepted", good, "of 720")

    for i in (0, 1):
        h = switch(g, upper[i], upper[i+1], lower[i], lower[i+1])
        errors, tops = scores(h)
        assert errors == Counter(octagon=4) and tops == set(rows[0][0])
        assert all(induced_three(g, v) == induced_three(h, v) for v in range(len(g)))
        changed = compare(g, h)
        diffs = [sum(votes(g, v)[t] != votes(h, v)[t] for v in range(len(g)))
                 for t in range(4)]
        assert diffs == changed == [0, 0, 0, 2*(1-i)]
        print("swap", i, i+1, "support changes", changed, "vote changes", diffs)


def marked_torus(w, h, marked):
    """Return vertices indexed by a class and two residue coordinates."""
    g = []
    labels = []
    num = {}
    for i in range(w):
        for j in range(h):
            for k in range(3 + int(marked and (i == 0 or j == 0))):
                num[k, i, j] = fresh(g)
                labels.append((k, i, j))
    for i in range(w):
        for j in range(h):
            b, z, a = (num[k, i, j] for k in range(3))
            for x in (z, num[2, (i+1) % w, j], num[2, i, (j+1) % h]):
                connect(g, b, x)
            connect(g, z, a)
            if (3, i, j) in num:
                connect(g, z, num[3, i, j])
    return g, labels


def axis_histogram(w, h, marked):
    # Record a concrete rooted representative in coordinates relative to its
    # root, identifying a simultaneous exchange of the two coordinates.
    assert min(w, h) > 8
    g, labels = marked_torus(w, h, marked)
    hist = Counter()
    crossings = 0
    for root, (_, i, j) in enumerate(labels):
        a, b, c, d = layers(g, root)
        ball = a | b | c | d | {root}

        def leaf_mark(v):
            return len(g[v]) == 3 and any(len(g[u]) == 1 for u in g[v])

        crossings += int(leaf_mark(root) and sum(leaf_mark(x) for x in c) == 4)

        def key(swap):
            rep = {}
            for v in ball:
                k, x, y = labels[v]
                u, t = (x-i+4) % w - 4, (y-j+4) % h - 4
                assert -4 <= u <= 4 and -4 <= t <= 4
                rep[v] = (k, t, u) if swap else (k, u, t)
            return rep[root], tuple(sorted(
                (rep[v], len(g[v]), tuple(sorted(rep[u] for u in g[v] & ball
                                               if v not in d or u not in d)))
                for v in ball))

        hist[min(key(False), key(True))] += 1
    assert crossings == int(marked)
    return hist


def matching():
    m, t = 21, 10
    square = axis_histogram(m, m, True)
    rect = axis_histogram(m-t, m+t, True)
    extra = axis_histogram(t, t, False)
    assert square == rect + extra
    assert sum(square.values()) == 3*m*m+2*m-1
    print("equal matching histograms at order", sum(square.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    all_chains()
    matching()
