"""Local incidence and propagation checks on expanded trivalent bodies.

This only checks singleton-neighbor propagation. The four-vertex
extension invariant and the final embedding are hand proofs.
"""
from collections import defaultdict, deque
from itertools import product
from random import Random

M = 16


def edge(G, x, y):
    assert x != y and y not in G[x]
    G[x].append(y)
    G[y].append(x)


def body(G, labels, name, kind):
    for side in range(2):
        for i in range(M):
            tree = [(name, side, i, r) for r in range(M-2)]
            for x, y in zip(tree, tree[1:]):
                edge(G, x, y)
            for x in tree:
                labels[x] = kind
            for j in range(M):
                pair = (i, j) if not side else (j, i)
                x = (name, 2, *pair)
                labels[x] = kind
                edge(G, x, tree[min(M-3, max(0, j-1))])
    return (name, 2, 0, 0), (name, 2, 1, 1)


def reachable(G, start, deleted):
    visited, q = {start}, [start]
    while q:
        for y in G[q.pop()]:
            if y not in visited and y not in deleted:
                visited.add(y)
                q.append(y)
    return visited


def core(G, deleted):
    marked = set()
    for _, side, i, j in deleted:
        if side == 2:
            marked.update([(0, i), (1, j)])
        else:
            marked.add((side, i))
    return {x for x in G if ((x[1], x[2]) not in marked if x[1] < 2
                            else (0, x[2]) not in marked and (1, x[3]) not in marked)}


def connectivity():
    G = defaultdict(list)
    body(G, {}, "body", "parity")
    for x in G:
        assert len(reachable(G, G[x][0], {x})) == len(G)-1
    rng = Random(414)
    for _ in range(500):
        deleted, prev = set(), set(G)
        for x in rng.sample(list(G), 4):
            deleted.add(x)
            c = core(G, deleted)
            assert c
            comp = reachable(G, min(c), deleted)
            assert c <= comp <= prev
            prev = comp
    print("one-vertex deletions and nested extensions", len(G), 2000)


def physical():
    G, labels = defaultdict(list), {"center": "parity"}
    for i in range(3):
        labels[i] = "unary"
        entry, exit1 = body(G, labels, ("first", i), "parity")
        middle, exit2 = body(G, labels, ("second", i), "equal")
        for j in range(5):
            labels[i, j] = "equal"
        for path in [[i, (i, 0), (i, 1), entry],
                     [exit1, (i, 2), (i, 3), (i, 4), middle],
                     [exit2, "center"]]:
            for x, y in zip(path, path[1:]):
                edge(G, x, y)
    assert all(1 <= len(G[x]) <= 3 for x in labels)
    return G, labels


def domains(G, labels, mask):
    out = {}
    for x, kind in labels.items():
        d = len(G[x])
        if kind == "unary":
            out[x] = set(range(1 + ((mask >> x) & 1)))
        elif kind == "equal":
            out[x] = {0, (1 << d)-1}
        else:
            out[x] = {z for z in range(1 << d) if z.bit_count() % 2 == 0}
    return out


def slopes(G, raw):
    return {x: {b for b in range(1 << len(G[x]))
                if all((z & b).bit_count() % 2 == 0 for z in dom)}
            for x, dom in raw.items()}  # Every list here includes zero.


def prune(G, dom):
    kept, queue = dom.copy(), deque(G)
    while queue:
        x = queue.pop()
        for a, y in enumerate(G[x]):
            b = G[y].index(x)
            possible = {(z >> a) & 1 for z in kept[x]}
            new = {z for z in kept[y] if ((z >> b) & 1) in possible}
            if new != kept[y]:
                kept[y] = new
                queue.append(y)
    return kept


def propagation():
    G, labels = physical()
    results = []
    for mask in range(8):
        raw = domains(G, labels, mask)
        D = prune(G, raw)
        dual = prune(G, slopes(G, raw))
        H = {}
        for x, dom in raw.items():
            flips = {0}
            for a, y in enumerate(G[x]):
                if not any((z >> a) & 1 for z in dual[x]):
                    assert not any((z >> G[y].index(x)) & 1 for z in dual[y])
                    flips |= {w | (1 << a) for w in flips}
            H[x] = {w ^ z for w, z in product(flips, dom)}
        results.append((sum(map(len, D.values())), sum(map(len, H.values()))))
    # 2 prefix sites, 3 intermediate sites. First body has 2 trivalent
    # attachments and M*M-2 bivalent crossing sites. Last attachment
    # is an equality site with one new flip.
    delta = (1 + 2 + 2, 1 + 5*2 + 4*(2*M*(M-2)+2) + 2*(M*M-2) + 2)
    for mask, pair in enumerate(results):
        assert pair == tuple(start + mask.bit_count()*step
                             for start, step in zip(results[0], delta))
    print("local vertices, initial counts, changes", len(G), results[0], delta)


if __name__ == "__main__":
    connectivity()
    propagation()
