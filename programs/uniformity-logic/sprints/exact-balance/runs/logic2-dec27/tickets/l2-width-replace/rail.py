"""Enumerate necessary local data for double coverage along a shortest path.

Negative labels encode path vertices (-j is x_j). Nonnegative labels are
side vertices, allowing coincidences. Each prefix keeps the attachment list
and required side edges. We enforce the shared-three-edge exclusion only
within the chosen pair of cycles at a single path edge. Forgetting previous
pair choices makes this an over-approximation.
"""

from collections import Counter
from itertools import combinations, pairwise


def feasible(ys, edges, size):
    adj = [set() for _ in range(size)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    cnt = Counter(ys)
    if any(len(nb) + cnt[i] > 3 for i, nb in enumerate(adj)):
        return False
    # Side walks of length d cannot span more than d+2 attachment indices.
    for i, x in enumerate(ys):
        seen = {x}
        for d in range(len(ys) - i - 3):
            if any(y in seen for y in ys[i + 3 + d:]):
                return False
            seen |= {a for b in seen for a in adj[b]}
    return True


def paths3(cycle):
    if len(cycle) == 3:
        return set()
    wrapped = cycle + cycle[:3]
    windows = (wrapped[j:j + 4] for j in range(len(cycle)))
    return {min(w, w[::-1]) for w in windows}


def options(ys, size):
    a, b, c, d = ys[-4:]
    j = len(ys) - 2
    edge = (-j, -j-1)
    yield edge + ((c,) if c == a else (c, a)) + (-j+1,)
    yield edge + (-j-2,) + ((d,) if d == b else (d, b))
    yield edge + ((c,) if c == b else (c, b))
    if b != c:
        for z in range(size + 1):
            if z not in (b, c):
                yield edge + (c, z, b)


def extend(ys, edges, size):
    for r, s in combinations(options(ys, size), 2):
        if paths3(r) & paths3(s):
            continue
        # Two fresh common neighbours would need distinct labels here.
        # Those two cycles always share the three-edge path via the rail.
        added = {(min(u, v), max(u, v)) for cycle in (r, s)
                 for u, v in pairwise(cycle) if u >= 0 and v >= 0}
        new_size = size + int(size in r or size in s)
        if feasible(ys, edges | added, new_size):
            yield ys, edges | added, new_size


def search(length):
    states = {((), frozenset(), 0)}
    counts = []
    for _ in range(length):
        new = set()
        for ys, edges, size in states:
            for u in range(size + 1):
                seq = ys + (u,)
                n = max(size, u + 1)
                if feasible(seq, edges, n):
                    if len(seq) < 4:
                        new.add((seq, edges, n))
                    else:
                        new.update(extend(seq, edges, n))
        states = new
        counts.append(len(states))
        if not states:
            break
    return counts, states


if __name__ == "__main__":
    counts, states = search(10)
    print("Prefixes with the exclusion:", counts)
    assert not states
