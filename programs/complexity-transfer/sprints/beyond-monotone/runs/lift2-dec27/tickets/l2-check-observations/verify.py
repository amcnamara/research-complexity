"""Deterministic finite controls for observations and actual prefix guards.

Small four-regular realization with three independent repetition cycles and
their parity duals. It exercises the fragment argument after splitting bits
among physical vertices. It is not a sample of the large host sequence.
"""
from collections import defaultdict
from itertools import combinations, product


def subsets(bits):
    w = bits
    while True:
        yield w
        if w == 0:
            return
        w = (w - 1) & bits


def physical():
    zones, controls = 12, range(3)
    roles, star, pins, adjacency, edges = [], [], {}, [], []

    def vertex(kind):
        roles.append(kind)
        star.append(0)
        adjacency.append(set())
        return len(roles) - 1

    def edge(x, y):
        assert x != y and y not in adjacency[x]
        adjacency[x].add(y)
        adjacency[y].add(x)
        mask = 1 << len(edges)
        edges.append((x, y))
        star[x] |= mask
        star[y] |= mask
        return mask

    # Record an accepting assignment and a contradiction for both data
    # switches shut. Switch 2 carries only padding.
    odd = vertex("odd")
    free = vertex("free")
    slopes, witness = 0, [0, 0]
    for i in controls:
        p = [vertex("equal") for _ in range(zones)]
        d = [vertex("even") for _ in range(zones)]
        for j in range(zones):
            primary = edge(p[j-1], p[j])
            dual = edge(d[j-1], d[j])
            if i < 2:
                witness[i] |= primary
                slopes |= dual
        owner = 3*i
        join = edge(p[owner], d[owner])
        output = edge(d[owner], odd if i < 2 else free)
        if i < 2:
            witness[i] |= join | output
            slopes |= join | output
        prev = p[owner]
        for _ in range((0, 1, 4)[i]):
            v = vertex("equal")
            wire = edge(prev, v)
            if i < 2:
                slopes |= wire
                witness[i] |= wire
            prev = v
        leaf = vertex("switch")
        pins[leaf] = 1 << i
        wire = edge(prev, leaf)
        if i < 2:
            slopes |= wire
            witness[i] |= wire

    live = star.copy()
    adj = [set(a) for a in adjacency]
    # Close every degree deficit by inert vertices of a cycle with a
    # diametral matching, translating addresses also on completion edges.
    deficits = [i for i, a in enumerate(adj) for _ in range(4-len(a))]
    core = [vertex("fixed") for _ in deficits]
    assert len(core) % 2 == 0 and len(core) >= 4
    live.extend([0] * len(core))
    adj.extend(set() for _ in core)
    for j, w in enumerate(core):
        edge(deficits[j], w)
        edge(core[j-1], w)
        if 2*j < len(core):
            edge(w, core[j+len(core)//2])
    assert all(len(a) == 4 for a in adjacency)
    shift = sum(1 << i for i in range(len(edges)) if (i*i+5*i+1) % 11 < 6)
    allowed = {}
    for v, role in enumerate(roles):
        t = shift & star[v]
        for enabled in range(2):
            choices = {
                "fixed": [0],
                "switch": [0, live[v]] if enabled else [0],
                "equal": [0, live[v]],
                "free": [0, live[v]],
                "odd": [x for x in subsets(live[v]) if x.bit_count() % 2],
                "even": [x for x in subsets(live[v]) if x.bit_count() % 2 == 0],
            }[role]
            allowed[v, enabled] = [x ^ t for x in choices]

    # The public odd charge is on the first completion vertex. Move it
    # by edge offsets along a path to the unique odd data equation.
    parent = {odd: None}
    queue = [odd]
    for v in queue:
        for w in sorted(adjacency[v]):
            if w not in parent:
                parent[w] = v
                queue.append(w)
    assert len(queue) == len(roles)
    offsets, v = 0, core[0]
    while v != odd:
        offsets |= star[v] & star[parent[v]]
        v = parent[v]
    offsets ^= slopes & shift
    for flags in range(8):
        for v in range(len(roles)):
            row = allowed[v, int(bool(flags & pins.get(v, 0)))]
            if flags & 3:
                choice = witness[0 if flags & 1 else 1] ^ shift
                assert choice & star[v] in row
            else:
                for x in row:
                    data = (x & slopes) ^ (offsets & star[v])
                    assert data.bit_count() % 2 == (v == core[0])

    def boundary(group, flags):
        # Project out an internal edge immediately after checking it.
        words, cut = {0}, 0
        for v in sorted(group):
            common = cut & star[v]
            row = allowed[v, int(bool(flags & pins.get(v, 0)))]
            words = {a ^ b for a in words for b in row if not (a ^ b) & common}
            cut ^= star[v]
        assert words and all(not x & ~cut for x in words)
        # Test that this is itself a coset, not just a list of power-of-two size.
        origin = next(iter(words))
        space = {0}
        for x in words:
            if x ^ origin not in space:
                space |= {y ^ x ^ origin for y in space}
        assert len(space) == len(words)
        return len(space).bit_length() - 1

    # Pins to the core never couple variables. Generate every connected
    # set in the live graph, including singletons of the inert core.
    sizes, checks = [], 0
    level = {frozenset([v]) for v in range(len(roles))}
    for size in range(1, zones//2 + 1):
        sizes.append(len(level))
        next_level = set()
        for group in level:
            local = sum(pins.get(v, 0) for v in group)
            baseline = boundary(group, 0)
            for flags in subsets(local):
                assert boundary(group, flags) == baseline + flags.bit_count()
                checks += 1
            for v in group:
                next_level.update(group | {w} for w in adj[v] - group)
        level = next_level

    # A disconnected extra component can coexist with a full neighborhood.
    tests = 0
    for leaf in pins:
        neighborhood = adjacency[leaf] | {leaf}
        for v in range(len(roles)):
            if v in neighborhood or adjacency[v] & neighborhood:
                continue
            group = neighborhood | {v}
            assert len(group) == zones//2
            for flags in range(8):
                gap = boundary(group, flags) - boundary(group, 0)
                assert gap == sum(bool(flags & pins.get(u, 0)) for u in group)
                tests += 1
    print("vertices", len(roles), "edges", len(edges), "active connected sets", sizes,
          "dimension checks", checks, "neighborhood plus isolate", tests)


def contexts():
    # A visible hub, shared by all tests in a family, and distinct contexts.
    # Check both signs of the count increment on the SAME chosen class.
    held = [0, 1, 1, 0, 1, 0]
    flags = list(product(range(2), repeat=len(held)))
    comparisons, negative = 0, 0
    for hub, table in product(range(2), range(256)):
        def count(values):
            first = sum((table >> (4*a + 2*b + hub)) & 1 for a, b in zip(values, held))
            second = sum((a or b) ^ hub for a, b in zip(values, held))
            return (first, second)
        zero = count(flags[0])
        classes = defaultdict(set)
        for i in range(len(held)):
            unit = tuple(int(i == j) for j in range(len(held)))
            pair = tuple(x-y for x, y in zip(count(unit), zero))
            classes[pair].add(i)
        for delta, ids in classes.items():
            for z in flags:
                if any(a and i not in ids for i, a in enumerate(z)):
                    continue
                assert count(z) == tuple(u+sum(z)*v for u, v in zip(zero, delta))
                comparisons += 1
                negative += min(delta) < 0
    # A visible neighbor can distinguish two hidden coordinates at fixed
    # weight. The *same* increments calculated before context changes fail.
    def tagged(z, ctx):
        return sum(a & b for a, b in zip(z, ctx))
    pair = [(1, 0), (0, 1)]
    assert {tagged(z, (1, 1)) for z in pair} == {1}
    assert {tagged(z, (1, 0)) for z in pair} == {0, 1}
    # A single shared test destroys additivity even with frozen context.
    def collision(z):
        return (z[0] & z[1]) ^ z[2]
    assert collision((1, 0, 0, 0)) == collision((0, 1, 0, 0)) == collision((0, 0, 0, 1))
    assert collision((1, 1, 0, 0)) != collision((1, 0, 0, 1))
    print("count checks", comparisons, "with a negative increment", negative,
          "context and overlap controls distinguished")


def locations():
    # Local collision control. Seven cells, three variables including
    # permission 3 and three full checks at the reserved socket 0.
    # On the link, the opposite end can reserve the same or another label.
    q = range(7)
    cases = 0
    for socket in (0, 1, 2):  # reserved, ordinary, linked
        for a, b in product(q, repeat=2):
            for u, v in (product(q, repeat=2) if socket == 2 else [(0, 0)]):
                free = sorted(set(q) - {u, v, 0})
                labels = {1: free[0], 2: free[1]}

                def at(edge, name):
                    # Consistent at both endpoints of every cycle edge.
                    if edge == (socket-1) % 4:
                        return {3: a, a: 3}.get(name, name)
                    if edge == socket:
                        return {0: b, b: 0}.get(name, name)
                    return name

                rows = set()
                for i in range(4):
                    for j in (1, 2, 3):
                        link = labels.get(j, 0) if i == 2 else 0
                        rows.add((i, at((i-1) % 4, j), at(i, j), link))
                        if i == 0:
                            rows.update((i, at(3, j), at(i, e), 0) for e in (4, 5, 6))
                        assert len({at(i, z) for z in q}) == len(q)
                assert len(rows) == 21
                optional = (socket, at((socket-1) % 4, 3), at(socket, 0), u)
                assert optional == (socket, a, b, u) and optional not in rows
                assert {u, v}.isdisjoint(labels.values())
                cases += 1
    print("socket placements", cases)


def guards():
    # The suffix of the cut inputs is arbitrary after the first mismatch.
    count = partial = 0
    for k in range(6):
        words = list(product(range(2), repeat=k))
        for target, real in product(words, repeat=2):
            first = next((j for j in range(k) if real[j] != target[j]), k)
            for tail in product(range(2), repeat=max(0, k-first-1)):
                cut = real[:first+1] + tail
                for y in range(2):
                    val = y
                    for a, c in reversed(list(zip(target, cut))):
                        val = (c & val) if a else (c | val)
                    assert val == (int(real > target) if real != target else y)
                    count += 1
                    # Keep only guards at exceptional prefixes on the
                    # target path. The first actual mismatch must be kept.
                    for mask in range(1 << k):
                        if first < k and not mask & (1 << first):
                            continue
                        val = y
                        for j in reversed(range(k)):
                            if mask & (1 << j):
                                val = (cut[j] & val) if target[j] else (cut[j] | val)
                        assert val == (int(real > target) if real != target else y)
                        partial += 1
    print("guard truth checks", count, "subsets retaining first mismatch", partial)


def windows():
    # Two-bit transcript, data predicate = first bit, n=2. Every prefix
    # uses a monotone threshold, with one selected prefix optionally testing
    # a subset of data, or only padding. Other thresholds see total weight.
    stats = defaultdict(int)
    for bad, (lo, hi) in product((None, 1, 2, 3), combinations(range(4), 2)):
        hi -= 1
        b = int(bad is not None)
        copies, g = b+1, hi-lo
        m = 3*g + copies*2
        data = range(1 << (2*copies))
        total = 2*copies + m
        band = [x for x in range(4) if lo <= x.bit_count() <= hi]
        # Include always true and always false regular tests. The sole
        # exception can occur at the root, left child or right child.
        choices = [list(range(total+2)) if j != bad else
                   ([(mask, t) for mask in data for t in range(1, mask.bit_count()+1)]
                    + [(None, t) for t in range(1, m+1)])
                   for j in (1, 2, 3)]
        for tests in product(*choices):
            def code(z, u):
                def step(j):
                    if bad == j:
                        mask, need = tests[j-1]
                        return int((u if mask is None else (z & mask).bit_count()) >= need)
                    return int(z.bit_count() + u >= tests[j-1])
                root = step(2)
                return 2*root + step(2*root+1)

            def e(a):
                return int(bad is not None and bad <= a)

            # Exhaust all states with only false copies saved. Clamp only
            # outside the feasible range, as in Window.lean.
            states = []
            for i in range(copies):
                for saved in ([0] if i == 0 else [0, 2]):
                    anchors = [code(saved, j) for j in range(m+1)]
                    assert anchors == sorted(anchors)
                    for u in range(m-1):
                        mark = e(anchors[u])
                        score = sum(anchors[u+lo:u+hi]) + 2*mark
                        assert score <= m-2
                        if i <= mark and u <= score:
                            states.append((score, i, u, saved, anchors[u+lo], anchors[u+hi]))
            high = max(states)[0]
            for score, i, u, saved, a, last in states:
                actual = [code(saved | (x << (2*i)), u) for x in band]
                if score < high:
                    if a != last:
                        stats["shift"] += 1
                    elif any((x & 1) and z < a for x, z in zip(band, actual)):
                        stats["pad"] += 1
                    elif any(not (x & 1) and z > a for x, z in zip(band, actual)):
                        stats["save"] += 1
                    continue
                assert a == last
                for x, z in zip(band, actual):
                    assert z >= a if x & 1 else z <= a
                    assert e(a) != e(z) or a == z
                    if b == 0:
                        assert z == a
                stats["maximizers"] += 1
                stats["nonconstant"] += len(set(actual)) > 1
            stats["cases"] += 1
    print("window counts", dict(stats))
    assert min(stats[key] for key in ("shift", "pad", "save", "nonconstant")) > 0


if __name__ == "__main__":
    physical()
    contexts()
    locations()
    guards()
    windows()
