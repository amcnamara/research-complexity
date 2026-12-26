"""Mutual proposal, label and weight checks on the split graph.

Small-instance parity maps here check output semantics. They are not the
probabilistic existence proof for the asymptotic degree parameters.
"""

from collections import Counter
from random import Random

K = 12


def graph(p):
    """Use public integer IDs and edge directions from right to left."""
    sides = []
    wires = []
    ports = [[], []]
    for color, (count, d) in enumerate(((p - 1, 2 * p - 1), (2 * p - 1, p - 1))):
        for _ in range(count):
            first = len(sides)
            ports[color].append([first + 2 * i for i in range(d)])
            sides.extend((color + i) % 2 for i in range(2 * d - 1))
            for j in range(first, first + 2 * d - 2):
                wires.append((j, j + 1) if sides[j] else (j + 1, j))
    for i, left in enumerate(ports[0]):
        for j, right in enumerate(ports[1]):
            wires.append((right[i], left[j]))

    incidence = [[] for _ in sides]
    for i, (a, b) in enumerate(wires):
        assert sides[a] == 1 and sides[b] == 0
        incidence[a].append(i)
        incidence[b].append(i)
    assert all(2 <= len(es) <= 3 for es in incidence)
    start = len(wires)
    groups = []
    for v, edges in enumerate(incidence):
        ids = list(range(start, start + len(edges)))
        start += len(edges)
        groups.append((v, edges, ids))
    assert start == 3 * len(wires)
    assert sum(1 if side else -1 for side in sides) == p
    return sides, wires, groups


def patterns(edges, ids):
    clauses = []
    for i, (e, s) in enumerate(zip(edges, ids, strict=True)):
        if i:
            old = ids[i - 1]
            clauses.extend(
                [{old: 1, s: 0}, {e: 1, s: 0}, {old: 0, e: 0, s: 1}, {old: 1, e: 1}]
            )
        else:
            clauses.extend([{e: 0, s: 1}, {e: 1, s: 0}])
    clauses.append({ids[-1]: 0})
    return clauses


def verify(p, data, word):
    sides, wires, groups = data
    left = [v for v, side in enumerate(sides) if not side]
    right = [v for v, side in enumerate(sides) if side]
    roots = [("root", i) for i in range(p)]
    labels = {v: None for v in roots}
    failures = set()
    arcs = []
    weight = 0
    for i, (a, b) in enumerate(wires):
        if word[i]:
            arcs.append(((a, i), (b, i)))
    for u, v in zip(left + roots, right, strict=True):
        arcs.append(((u, -1) if isinstance(u, int) else u, (v, -1)))

    for v, edges, ids in groups:
        clauses = patterns(edges, ids)
        ports = [(v, i) for i in [-1, *edges]]
        active = [(v, i) for i in edges if word[i]]
        labels.update((x, None) for x in ports)
        site = list(ports)
        bad = []
        for j, pattern in enumerate(clauses):
            label = v, j
            slots = [(v, j, t) for t in range(2)]
            site.extend(slots)
            cycle = [("cycle", v, j, t) for t in range(3)]
            labels.update((x, label) for x in slots + cycle)
            arcs += [(cycle[0], cycle[1]), (cycle[1], cycle[2])]
            if all(word[i] == value for i, value in pattern.items()):
                failures.add(label)
                bad.append(j)
            else:
                arcs.append((cycle[2], cycle[0]))

        # Verify the signed update-level identity independently of the wiring.
        prev = local = 0
        for i, (x, s) in enumerate(zip(edges, ids, strict=True)):
            term = word[s] - prev - word[x]
            if term:
                assert any(
                    j in bad for j in (range(4 * i - 2, 4 * i + 2) if i else range(2))
                )
            local += term
            prev = word[s]
        if not prev:
            assert len(clauses) - 1 in bad
        local += 1 - prev
        assert local == 1 - len(active)
        weight += local if sides[v] else -local

        start, end = ([ports[0]], active) if sides[v] else (active, [ports[0]])
        gap = len(start) - len(end)
        if gap:
            assert bad and abs(gap) <= 2
            (end if gap > 0 else start).extend((v, bad[0], t) for t in range(abs(gap)))
        path = [start[0], *(x for x in site if x not in start + end), end[0]]
        arcs.extend(zip(path, path[1:]))
        arcs.extend(zip(start[1:], end[1:], strict=True))

    assert weight == p
    assert all(a != b and a in labels and b in labels for a, b in arcs)
    succ, pred = dict(arcs), {b: a for a, b in arcs}
    assert len(succ) == len(pred) == len(arcs)
    for v in labels:
        succ.setdefault(v, v)
        pred.setdefault(v, v)
    actual = {(v, w) for v, w in succ.items() if pred[w] == v}
    assert actual == set(arcs)
    starts = {a for a, _ in actual}
    assert all(root in starts and pred[root] == root for root in roots)
    assert {labels[x] for x in labels if x not in starts} == failures

    # Test mutuality and rule out accidentally collapsed parallel edges.
    undirected = arcs + list(zip(roots[1::2], roots[2::2], strict=True))
    nbr = {v: set() for v in labels}
    for a, b in undirected:
        nbr[a].add(b)
        nbr[b].add(a)
    assert sum(map(len, nbr.values())) == 2 * len(undirected)
    assert all(1 <= len(ns) <= 2 for ns in nbr.values())
    degree = {v: sum(v in nbr[u] for u in nbr[v]) for v in labels}
    assert degree[roots[0]] == 1
    assert {labels[x] for x in labels if x != roots[0] and degree[x] != 2} == failures
    return failures


def binary_input(seed, size, rng):
    """Give random addresses, realize each prescribed seed bit, check decoding."""
    a = rng.getrandbits(size * K)
    b0, b1 = rng.getrandbits(size * K), rng.getrandbits(size * K)
    selected = (b0 & ~a) | (b1 & a)
    changes = 0
    for i in range(size):
        group = (selected >> (K * i)) & ((1 << K) - 1)
        if group.bit_count() % 2 != (seed >> i) & 1:
            changes |= 1 << (K * i)
    b0 ^= changes & ~a
    b1 ^= changes & a
    selected = (b0 & ~a) | (b1 & a)
    got = sum(
        (((selected >> (K * i)) & ((1 << K) - 1)).bit_count() % 2) << i
        for i in range(size)
    )
    assert got == seed
    return got


def test(p, q, rows):
    data = graph(p)
    _, wires, groups = data
    n = 3 * len(wires)
    assert n <= q * q and rows > 2
    masks = []
    for i in range(n):
        a, b = divmod(i, q)
        masks.append(sum(1 << (j * q + (a * j + b) % q) for j in range(rows)))
    size = q * rows
    rng = Random(42 + p)
    targets = {}
    for v, edges, ids in groups:
        for j, clause in enumerate(patterns(edges, ids)):
            seed = 0
            for ix in clause:
                private = masks[ix]
                for other in clause:
                    if ix != other:
                        private &= ~masks[other]
                assert private
                if clause[ix]:
                    seed |= private & -private
            targets[v, j] = seed
    assert len(targets) == 8 * len(wires) - len(groups)
    covered = Counter()
    for label, seed in targets.items():
        bits = binary_input(seed, size, rng)
        word = [(bits & mask).bit_count() % 2 for mask in masks]
        failures = verify(p, data, word)
        assert label in failures
        covered.update(failures)
    assert set(covered) == set(targets)
    for seed in [0, 2**size - 1] + [rng.getrandbits(size) for _ in range(24)]:
        bits = binary_input(seed, size, rng)
        verify(p, data, [(bits & mask).bit_count() % 2 for mask in masks])
    for value in (0, 1):
        verify(p, data, [value] * n)
    return n, size, len(targets), len(targets) + 28


if __name__ == "__main__":
    for example in [(3, 11, 5), (5, 23, 7)]:
        print(
            "Prime, logical bits, seed bits, labels, tests", example[0], *test(*example)
        )
