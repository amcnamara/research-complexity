"""Audit local port wirings and the complete answer set on small inputs."""

from collections import Counter
from itertools import combinations, product
from random import Random

from checks import prefix_errors, words

ROOT = (-1, 0)


def clauses(d):
    return [(0, 1), (0, 2)] + list(product(range(1, d), range(4))) + [(d, 0)]


def site(x, s, role):
    """Port 0 is permanent. At a hole the last edge is the vacancy."""
    d = len(x)
    errors = prefix_errors(x, s)
    outputs = clauses(d)
    assert errors <= set(outputs) and len(outputs) == 4 * d - 1
    assert bool(errors) == (
        sum(x) != 1 or s != tuple(int(any(x[:i])) for i in range(1, d + 1))
    )
    selected = x[:-1] if role == "hole" else x
    ports = 1 + len(selected)
    active = [i + 1 for i, flag in enumerate(selected) if flag]
    filler = ports + 2 * len(outputs)
    vertices = list(range(filler + 2))
    labels = {ports + 2 * i + j: key for i, key in enumerate(outputs) for j in range(2)}

    def reserve(n):
        label = min(errors)
        base = ports + 2 * outputs.index(label)
        assert n <= 2
        return list(range(base, base + n))

    if role == "parity":
        ends = [0, *active]
        if len(ends) % 2:
            ends += reserve(1)
        start, end = ends[::2], ends[1::2]
    else:
        start, end = ([0], active) if role == "pigeon" else (active, [0])
        gap = len(start) - len(end)
        if gap > 0:
            end += reserve(gap)
        elif gap < 0:
            start += [filler] if role == "hole" else reserve(-gap)
    assert len(start) == len(end) > 0
    assert len(set(start + end)) == 2 * len(end)
    unused = [v for v in vertices if v not in start + end]
    path = [start[0], *unused, end[0]]
    arcs = list(zip(path, path[1:])) + list(zip(start[1:], end[1:], strict=True))

    inc = Counter(v for _, v in arcs)
    out = Counter(u for u, _ in arcs)
    if role == "parity":
        deg = inc + out + Counter([0, *active])
        for v in vertices:
            assert deg[v] == 2 or (deg[v] == 1 and labels[v] in errors)
    else:
        inc.update([0] if role == "pigeon" else active)
        out.update(active if role == "pigeon" else [0])
        for v in vertices:
            assert (inc[v], out[v]) in ((1, 1), (0, 1), (1, 0))
            if out[v] == 0:
                assert labels[v] in errors
            if inc[v] == 0 and labels.get(v) not in errors:
                assert v == filler and role == "hole" and not active
    return vertices, labels, arcs


def local():
    count = legal_sources = 0
    for d in range(1, 7):
        for word in words(2 * d):
            x, s = word[:d], word[d:]
            site(x, s, "parity")
            count += 1
            if d <= 3:
                site(x, s, "pigeon")
                count += 1
            if 2 <= d <= 4:
                site(x, s, "hole")
                count += 1
                if not any(x[:-1]) and not prefix_errors(x, s):
                    legal_sources += 1
    return count, legal_sources


def graph(h):
    """Use the complete h by h-1 graph at h=2,3. Anchor the last pigeon at hole 0."""
    pigeons = range(h)
    holes = range(h, 2 * h - 1)
    edges = list(product(pigeons, holes))
    links = []
    for u, v in edges:
        anchor = h + u % (h - 1)
        if v != anchor:
            links.append((anchor, v))
    slots = {}
    n = 2 * h - 1
    for v in holes:
        count = 1 + sum(v in link for link in links)
        clique = list(range(n, n + count + count % 2))
        slots[v] = iter(clique)
        edges.extend(combinations(clique, 2))
        edges.append((v, next(slots[v])))
        n += len(clique)
    edges.extend((next(slots[a]), next(slots[b])) for a, b in links)
    assert n % 2 == 1 and len({frozenset(e) for e in edges}) == len(edges)
    incidence = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        incidence[a].append(i)
        incidence[b].append(i)
    return edges, incidence


def audit(h, edges, incidence, word, directed):
    labels = {ROOT: None}
    bad = set()
    arcs = []
    pos = len(edges)
    for v, incident in enumerate(incidence):
        x = tuple(word[i] for i in incident)
        s = word[pos : pos + len(incident)]
        pos += len(incident)
        failed = prefix_errors(x, s)
        for key in clauses(len(x)):
            label = (v, key)
            triangle = [("check", label, i) for i in range(3)]
            labels.update((z, label) for z in triangle)
            arcs.extend(zip(triangle, triangle[1:]))
            if key in failed:
                bad.add(label)
            else:
                arcs.append((triangle[-1], triangle[0]))

        if directed and v >= 2 * h - 1:
            continue
        role = ("pigeon" if v < h else "hole") if directed else "parity"
        vertices, fixed, internal = site(x, s, role)
        for i in vertices:
            labels[v, i] = (v, fixed[i]) if i in fixed else None
        arcs.extend(((v, a), (v, b)) for a, b in internal)
    assert pos == len(word) and bad
    if directed:
        arcs.append((ROOT, (h - 1, 0)))
        arcs.extend(((h + i, 0), (i, 0)) for i in range(h - 1))
    else:
        arcs.append((ROOT, (0, 0)))
        arcs.extend(((i, 0), (i + 1, 0)) for i in range(1, len(incidence), 2))
    for j, (a, b) in enumerate(edges):
        if word[j] and (not directed or a < h):
            arcs.append(
                ((a, 1 + incidence[a].index(j)), (b, 1 + incidence[b].index(j)))
            )

    # Reconstruct actual mutual edges from the individual proposals.
    assert all(a in labels and b in labels and a != b for a, b in arcs)
    if directed:
        succ, pred = dict(arcs), {b: a for a, b in arcs}
        assert len(succ) == len(pred) == len(arcs)
        for v in labels:
            succ.setdefault(v, v)
            pred.setdefault(v, v)
        live = {(v, w) for v, w in succ.items() if pred[w] == v}
        assert live == set(arcs)
        used = {v for v, _ in live}
        assert ROOT in used and ROOT not in {w for _, w in live}
        reported = {labels[v] for v in labels if v not in used}
    else:
        adj = {v: set() for v in labels}
        for a, b in arcs:
            adj[a].add(b)
            adj[b].add(a)
        assert sum(map(len, adj.values())) == 2 * len(arcs)
        assert all(len(neighbors) in (1, 2) for neighbors in adj.values())
        degree = {v: sum(v in adj[w] for w in adj[v]) for v in adj}
        assert degree[ROOT] == 1
        reported = {labels[v] for v in degree if v != ROOT and degree[v] != 2}
    assert reported == bad


def global_checks(h):
    edges, incidence = graph(h)
    size = 3 * len(edges)
    if h == 2:
        tests = words(size)
    else:
        rng = Random(20261226)
        tests = [
            tuple(bit ^ (j == i) for j in range(size))
            for bit in (0, 1)
            for i in range(-1, size)
        ]
        tests += [tuple(rng.randrange(2) for _ in range(size)) for _ in range(128)]
    count = 0
    for word in tests:
        for directed in (False, True):
            audit(h, edges, incidence, word, directed)
        count += 1
    return size, count


if __name__ == "__main__":
    print("Site words and legal extra source cases", local())
    print("Logical bits and full inputs at two pigeons", global_checks(2))
    print("Logical bits and sampled inputs at three pigeons", global_checks(3))
