"""Finite wiring controls. A vertex here denotes a matched pair, an arc a real edge."""
from collections import Counter, defaultdict


def build(rows, data):
    # data is a fixed set of directed off-diagonal edges in the old host.
    for v in range(rows):
        a, b, c, u, w, y = range(6 * v, 6 * v + 6)
        for x in (a, b, c, u, w, y):
            yield x, x, (v, v) if x == b else True
        yield a, b, True
        yield b, c, True
        yield c, a, False
        yield u, w, False
        yield w, y, False
        yield y, u, False
        yield a, u, False
        yield u, c, False
        if v:
            yield y - 6, w, False
            yield w, y - 6, False
        for s, t in sorted(data):
            if max(s, t) != v:
                continue
            out_port = sum(i == s and j < t for i, j in data)
            in_port = sum(j == t and i < s for i, j in data)
            assert out_port < 2 and in_port < 2
            yield 6 * s + 1 + out_port, 6 * t + in_port, (s, t)


def outside_cycles(edges):
    # Compute directed reachability on the labels, with loops marking live pairs.
    adj = defaultdict(set)
    for i, j in edges:
        adj[i].add(j)
    reach = {}
    for i in adj:
        seen, todo = {i}, [i]
        while todo:
            for j in adj[todo.pop()]:
                if j not in seen:
                    seen.add(j)
                    todo.append(j)
        reach[i] = seen
    return {(i, j) for i, j in edges if i not in reach[j]}


def check(rows, data):
    edges, labels, counts = set(), Counter(), Counter()
    deg_left, deg_right = Counter(), Counter()
    for i, j, label in build(rows, data):
        assert (i, j) not in edges
        if i != j:
            assert (i, i) in edges and (j, j) in edges
        edges.add((i, j))
        deg_left[i] += 1
        deg_right[j] += 1
        assert max(deg_left[i], deg_right[j]) <= 3
        missing = outside_cycles(edges)
        assert len(missing) <= 2
        counts[len(missing)] += 1
        if isinstance(label, tuple):
            labels[label] += 1
            assert not missing
    assert counts[2] == 2 * rows
    assert len(edges) == 16 * rows - 2 + len(data) <= 18 * rows
    assert labels == Counter(data | {(v, v) for v in range(rows)})
    return counts


if __name__ == "__main__":
    total = Counter()
    for n in (1, 3, 4, 7, 12, 19):
        for shifts in ((), (1,), (1, -1), (2, 3)):
            old = {(i, (i + d) % n) for i in range(n) for d in shifts if d % n}
            total.update(check(n, old))
    print("Prefixes by number of edges outside cycles", sorted(total.items()))
    print("Prefixes checked", sum(total.values()))
