"""Finite tests on complete source graphs and their actual tuple subdivisions."""
from collections import defaultdict, deque
from itertools import combinations, product
from random import Random


def connect(adj, a, b):
    assert a != b and b not in adj[a]
    adj[a].append(b)
    adj[b].append(a)


def build(n, h, irregular, path_graph=False):
    """Make the same host for both modes. Keep edges in a fixed local order."""
    roles, stars, placements, src, W = [], [], [], [], 0

    def add(kind):
        roles.append(kind)
        stars.append([])
        return len(stars) - 1

    def link(v, w, length=1, kind="through"):
        first = None
        for _ in range(length - 1):
            new = add(kind)
            if first is None:
                first = new
            connect(stars, v, new)
            v = new
        connect(stars, v, w)
        return first

    def tree(leaves, top=False):
        role = "top" if top else "even"
        root = add(role)
        if len(leaves) == 1:
            link(root, leaves[0], 2, "through")
        else:
            j = 1 if irregular else len(leaves) // 2
            link(root, tree(leaves[:j], top), 2 if top else 1)
            link(root, tree(leaves[j:], top), 2 if top else 1)
        return root

    units = []
    for g in range(h):
        labels = defaultdict(list)
        for v in range(n):
            inc = [w for w in range(n) if w != v and (not path_graph or abs(w-v) == 1)]
            for bits in product(range(2), repeat=len(inc)):
                src.append((g, v, bits))
                names = [(min(v, w), max(v, w), b) for w, b in zip(inc, bits)]
                if v == 0:
                    names.append("unit")
                path = [add("path") for _ in names]
                W += len(path)
                for u, name in zip(path, names):
                    labels[name].append(u)
                if len(path) == 1:
                    placements.append((path[0], path[0]))
                for i, (u, w) in enumerate(zip(path, path[1:])):
                    p = link(u, w, 3 if i == 0 else 1 + i % 2)
                    if i == 0:
                        placements.append((u, p))
        for label, items in labels.items():
            root = tree(items)
            if label == "unit":
                units.append(root)
                roles[root] = "unit"
    top = tree(units, True)
    roles[top] = "root"
    # Save the effective incidence orders before making a four-regular host.
    used = [tuple(s) for s in stars]
    spare = [u for u, s in enumerate(stars) for _ in range(4-len(s))]
    core = [add("spare") for u in spare]
    assert len(core) % 2 == 0 and len(core) >= 6
    for i, v in enumerate(core):
        connect(stars, v, core[i-1])
        connect(stars, v, spare[i])
        if i < len(core) // 2:
            connect(stars, v, core[i + len(core)//2])
    assert all(len(set(s)) == len(s) == 4 for s in stars)
    tops = {}
    for mode in ["AND", "OR"]:
        masks = set()
        for u, kind in enumerate(roles):
            inc = used[u] if kind != "spare" else ()
            if mode == "AND" and kind in {"top", "root"}:
                inc = ()
            if mode == "AND" and kind == "unit":
                inc = inc[:-1]   # the top link was attached last
            odd = kind == ("root" if mode == "OR" else "unit")
            for size in range(len(inc) + 1):
                if kind in {"through", "path"}:
                    if size not in {0, len(inc)}:
                        continue
                elif size % 2 != odd:
                    continue
                masks.update((u, tuple(sorted(t))) for t in combinations(inc, size))
        tops[mode] = masks
    free = [[(u, tuple(sorted(used[u]))) for u in pair] for pair in placements]
    assert len({pair[0] for pair in free}) == len(src)
    if not path_graph:
        assert len(set(sum(free, []))) == 2*len(src)
    assert all(set(sum(free, [])) <= z for z in tops.values())
    return stars, tops, free, src, W


def count(word, both=False):
    """Use only supplied masks, including when the layout is ambiguous."""
    starts, stop = set(), set()
    move = defaultdict(list)
    for u, t in word:
        if len(t) == 3:
            starts.update((u, w) for w in t)
        if len(t) == 1:
            stop.add((t[0], u))
        if len(t) == 2:
            v, w = t
            move[v, u].append((u, w))
            move[w, u].append((u, v))
    rev = defaultdict(list)
    for state, choices in move.items():
        if len(choices) >= 2:
            stop.add(state)
        for nxt in choices:
            rev[nxt].append(state)
    if both:
        stop.update((v, u) for u, v in starts)
        starts.update((v, u) for u, v in stop)
    queue = deque(stop)
    while queue:
        for u in rev[queue.popleft()]:
            if u not in stop:
                stop.add(u)
                queue.append(u)
    return len(starts & stop)


def equations(stars):
    ids = {(v, w): i for i, (v, w) in enumerate(
        (v, w) for v, inc in enumerate(stars) for w in inc if v < w)}
    return [[(w, 2*ids[min(v, w), max(v, w)] + 1) for w in inc]
            for v, inc in enumerate(stars)]


def inconsistent(eqs, word, charge):
    """Two independent cells on each edge. Reserve bit zero for the RHS."""
    basis = {}
    for u, mask in word:
        row = int(u in charge)
        for w, j in eqs[u]:
            row |= 1 << (j + (w in mask))
        while row > 1:
            i = row.bit_length() - 1
            if i not in basis:
                basis[i] = row
                break
            row ^= basis[i]
        if row == 1:
            return True
    return False


def replay(n, irregular):
    rng = Random(12 + n)
    h = 2
    adj, tops, free, src, W = build(n, h, irregular)
    assert W == h*((n-1)*n+1)*2**(n-1)
    M = len(src)
    host = equations(adj)
    small = equations([[u for u in range(n) if u != v] for v in range(n)])
    group = [[(v, tuple(u for (u, _), b in zip(small[v], bits) if b))
              for v in range(n) for bits in product(range(2), repeat=n-1)]
             for _ in range(h)]
    faces = []
    for i in range(3):
        # Shift the controlled site one step towards the next path vertex.
        # All the other positions on the same chain always use equality.
        faces.append([pair[i if i < 2 else j % 2] for j, pair in enumerate(free)])
    assert not (set(faces[0]) & set(faces[1]))
    assert len(set(faces[0]) & set(faces[2])) == M//2
    counts = defaultdict(int)
    for mode, top in tops.items():
        bottom = [top - set(positions) for positions in faces]
        other = tops["AND" if mode == "OR" else "OR"]
        assert all(not (a <= other) for a in bottom)
        assert count(top) == W and all(count(b) == W - M for b in bottom)
        anchor_count = count(top, True)
        assert anchor_count <= 15*W
        for face, positions in enumerate(faces):
            for _ in range(12):
                marks = [rng.random() < rng.choice((0.10, 0.85)) for _ in range(M)]
                if _ == 0:
                    marks = [False]*M
                if _ == 1:
                    marks = [True]*M
                if _ in (2, 3):
                    marks = [(g == _-2) for g, v, a in src]
                z = bottom[face] | {p for p, on in zip(positions, marks) if on}
                assert count(z) == W - M + sum(marks)
                assert count(z, True) == anchor_count - 2*(M-sum(marks))
                counts["counts"] += 1
                local = [inconsistent(small, [p for p, on in zip(group[g],
                          marks[g*(M//h):(g+1)*(M//h)]) if on], {0}) for g in range(h)]
                want = (any if mode == "OR" else all)(local)
                assert inconsistent(host, z, {0, 1, 2}) == want
                counts[mode + str(want)] += 1
                # A single word lying in two cubes. The free variables,
                # their order and the identities of tested ports may differ.
                overlap = z | bottom[2]
                score = count(overlap)
                assert score == W - M + len(overlap.intersection(positions))
                assert score == W - M + len(overlap.intersection(faces[2]))
                assert count(overlap, True) == anchor_count-2*(M-len(overlap.intersection(positions)))
                counts["overlaps"] += 1
        for p in faces[0]:
            assert count(top - {p}) == W-1
            counts["individual toggles"] += 1
    print("source K", n, "skew", irregular, "host", len(adj), "M", M, "W", W, dict(counts))


def short_paths(n):
    # Degree-one tuple sites can themselves become terminals.
    adj, tops, free, src, W = build(n, 1, True, True)
    sites = {p[0] for p in free}
    assert len(sites) == 4 + 4*(n-2)
    failures = tests = 0
    for top in tops.values():
        full = count(top, True)
        for bits in product(range(2), repeat=len(sites)):
            off = {p for p, b in zip(sorted(sites), bits) if not b}
            tests += 1
            if count(top - off, True) != full - 2*len(off):
                failures += 1
    print("path", n, "sites", len(src), "two-end tests", tests, "failures", failures)
    assert (failures == 0) == (n >= 3)


if __name__ == "__main__":
    for n in (2, 3):
        short_paths(n)
    for n in (4, 5):
        for irregular in (False, True):
            replay(n, irregular)
