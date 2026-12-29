"""Routing and closure checks independent of any projection arithmetic."""
from collections import Counter
from itertools import product


def node(h, j, a, b):
    low = (1 << (h-j))-1
    return (j, (a & low) | (b & ~low))


def path(h, a, b):
    return tuple(node(h, j, a, b) for j in range(h+1))


for h in range(1, 9):
    p = 1 << h
    vertices, edges = Counter(), Counter()
    for a, b in product(range(p), repeat=2):
        seq = path(h, a, b)
        vertices.update(seq)
        edges.update(zip(seq, seq[1:]))
    assert len(vertices) == p*(h+1) and set(vertices.values()) == {p}
    assert len(edges) == 2*p*h and set(edges.values()) == {p//2}
print("incidences verified through", p, "versions")


def copies(v):
    j, i = v
    if j in (0, 4):
        return (i,)
    if v == (3, 2):
        return (0, 1, 6)
    if v == (3, 4):
        return (2, 3, 7)
    return (i % 6, 6+i % 5, 11+i % 5)


# Diagnostic with two successive losses and a separate bad edge.
V = range(16)
edge = ((0, 8), (1, 8))
initial = {0, 1}


def discarded(bad, a, b):
    seq = path(4, a, b)
    return edge in zip(seq, seq[1:]) or any(
        sum(i in bad for i in copies(v)) > 1 for v in seq[1:-1])


def grow(K):
    return initial | {b for b in V if sum(discarded(K, a, b) for a in V) >= 8}


K = initial
sizes = [len(K)]
while K != grow(K):
    assert K < grow(K)
    K = grow(K)
    sizes.append(len(K))
assert sizes == [2, 4, 6] and K == set(range(6))


def vote(answers):
    return sum(f for f in (1, 2) if 2*sum(bool(a & f) for a in answers) > len(answers))


def propagate(value, err, exact, absent):
    tables = {((0, a), a): {a: err if a in K else value} for a in V}
    for stage in range(1, 5):
        for index in V:
            dst = (stage, index)
            for v in copies(dst):
                out = tables[dst, v] = {}
                for a in V:
                    if node(4, stage, a, index) != dst:
                        continue
                    pred = node(4, stage-1, a, index)
                    incoming = []
                    for u in copies(pred):
                        flags = tables[pred, u][a]
                        if u in K or (pred, dst) == edge:
                            flags = err
                        incoming.append(flags)
                    answer = vote(incoming)
                    if v in K:
                        answer = err
                    elif not exact and (v+stage) % 4 == absent:
                        answer = 0
                    out[a] = answer
    for b in V:
        if b in K:
            continue
        reply = tables[(4, b), b]
        failed = {a for a in V if a in K or discarded(K, a, b)}
        assert len(failed) < 8
        for a in set(V)-failed:
            assert reply[a] in ((value,) if exact else (0, value))
        # A repetition code suffices for this one-symbol test.
        result = vote(list(reply.values()))
        assert result in ((value,) if exact else (0, value))


cases = list(product((1, 2), range(4), (False, True), range(4)))
for trial in cases:
    propagate(*trial)
print("closure sizes", sizes, "channel trials", len(cases))
