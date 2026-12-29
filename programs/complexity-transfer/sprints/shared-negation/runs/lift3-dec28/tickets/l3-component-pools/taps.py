"""Local symbolic check of matching and multiplicity at path taps.

The substrate is abstracted to the forced wire between two opposite unary
ends. This checks incidence sets, never searches for a satisfying assignment.
"""
from collections import defaultdict


def family(length, taps, last, translation):
    stars = {}
    for i in range(length + 2):
        wire = frozenset(j for j in (i-1, i) if 0 <= j <= length)
        pins = [length+1+2*i+j for j in range(taps.get(i, 0))]
        for p in pins:
            stars[-p] = {frozenset({p}): translation(p)}
        stars[i] = {}
        for use in (False, True):
            for mask in range(1 << len(pins)):
                slope = (wire if use else frozenset()) | frozenset(
                    p for j, p in enumerate(pins) if mask >> j & 1)
                if slope:
                    stars[i][slope] = ((last if i == length+1 else 0)
                                       + sum(map(translation, slope))) % 2
    return stars


def trim(raw):
    nodes = {(i, s) for i in raw for s in raw[i]}
    while True:
        support = defaultdict(set)
        for i, s in nodes:
            for a in s:
                support[a].add((i, s))
        keep = {(i, s) for i, s in nodes
                if all(any(j != i and (len(s) > 1 or len(t) > 1) for j, t in support[a])
                       for a in s)}
        if nodes == keep:
            return nodes, support
        nodes = keep


def check(length, taps, last, translation):
    raw = family(length, taps, last, translation)
    nodes, S = trim(raw)
    wire = [(i, frozenset(j for j in (i-1, i) if 0 <= j <= length))
            for i in range(length+2)]
    assert set(wire) <= nodes
    assert sum(raw[i][s] for i, s in wire) % 2 == last
    reached = {wire[0]}
    todo = [wire[0]]
    while todo:
        _, row = todo.pop()
        for a in row:
            for node in S[a]-reached:
                reached.add(node)
                todo.append(node)
    assert reached == nodes
    assert all(len(v) >= 2 for v in S.values())
    score = sum(len(v)-2 for v in S.values())
    assert score >= len(taps)
    mult = max(map(len, S.values()))
    assert (mult >= 5) == (2 in taps.values())
    def flag(i, a):
        return any(a in u and j == i and len(u) == 2 and k == i and
                   u < v and len(v) == 3 for j, u in S[a] for k, v in S[a])
    assert any(flag(i, i) and flag(i+1, i) for i in range(length+1)) == any(
        i+1 in taps for i in taps)
    return len(nodes), score, mult


if __name__ == "__main__":
    count = 0
    for w in (2, 4, 8, 16, 32):
        n = 2*w
        L = w*(4*n+8)
        for extra in ({}, {3*n+1: 1}, {3*n+3: 2}):
            answers = set()
            for last in (0, 1):
                for shift in (lambda a: 0, lambda a: 1, lambda a: (a >> 1) % 2):
                    answers.add(check(L, {3*i: 1 for i in range(1, n+1)} | extra, last, shift))
                    count += 1
            assert len(answers) == 1
            if not extra:
                s, c, r = answers.pop()
                assert s >= w*(c+1) and r == 3
    print("path checks", count)
