"""Audit of the geometric selection and donor rules in movement.md.

Each walk is just a finite list of unit displacements and input advances.
There are no machine instructions, target values or recognition routines.
Use constant control, symbols and blank cell contents to isolate geometry.
"""

from collections import Counter, defaultdict
from itertools import combinations, product

N, K = 5, 4


def traces(budget):
    for length in range(N, N+3):
        for moves in product((-1, 0, 1), repeat=length):
            if sum(map(abs, moves)) > budget:
                continue
            for advances in combinations(range(length), N):
                yield tuple(zip(moves, (int(i in advances) for i in range(length))))


def geometry(path):
    old = []
    edges = Counter()
    prefix = Counter()
    steps = []
    cell = cursor = 0
    stack = Counter()
    for move, inc in path:
        key = (cell, cursor >= K)
        address = key + (stack[key],)
        stack[key] += 1
        edge = min(cell, cell + move) if move else None
        steps.append((cell, cursor, edge, address))
        if inc:
            old.append(cell)
        if move:
            edges[edge] += 1
            if cursor < K:
                prefix[edge] += 1
        cursor += inc
        cell += move
    assert cursor == N
    return sorted(old[:K]), edges, prefix, steps


def certificate(path, t, w, c):
    old, edges, prefix, steps = geometry(path)
    assert sum(edges.values()) <= w*c
    lo, hi = old[t-1], old[-t]
    wide = hi-lo >= w
    if wide:
        cut = next(i for i in range(lo, hi) if edges[i] <= c)
        selected = (cut,)
        skipped = cut-lo
    else:
        a = next(i for i in range(lo-1, lo-w-1, -1) if prefix[i] <= c)
        b = next(i for i in range(hi, hi+w) if prefix[i] <= c)
        assert b-a <= 3*w
        selected = (a, b)
        skipped = lo-1-a + b-hi
    key = [wide, lo, hi, selected]
    log = []
    chunks = []
    start = 0
    owned = []
    costs = [0, 0]
    stops = []
    flags = set()
    for j, (cell, cursor, edge, _) in enumerate(steps):
        move, inc = path[j]
        use = cell <= cut if wide else cursor < K and a < cell <= b
        costs[int(use)] += abs(move)
        if inc and use:
            owned.append(cursor)
        if edge in selected and (wide or cursor < K):
            log.append((edge, move, cursor+inc))
            if inc == 0:
                flags.add("paused crossing")
            if cursor == K-1 and inc:
                flags.add("prefix stop crossing")
            if cursor == N:
                flags.add("marker crossing")
            stops.append(j+1)
        if not wide and cursor == K-1 and inc:
            end = cell+move
            key.append((end if a < end <= b else None))
            if j+1 not in stops:
                stops.append(j+1)
    for end in stops + [len(path)]:
        if start < end:
            cell, cursor = steps[start][:2]
            use = cell <= cut if wide else cursor < K and a < cell <= b
            tagged = tuple((path[j], steps[j][3]) for j in range(start, end))
            chunks.append((use, tagged))
        elif wide:
            # A last crossing on the last step can precede an empty visit.
            chunks.append((not chunks[-1][0], ()))
        start = end
    if skipped:
        flags.add("skipped expensive boundary")
    if len(log) > len(set(e for e, _, _ in log)):
        flags.add("repeated crossing")
    if not wide:
        assert K-len(owned) <= 2*(t-1)
    else:
        assert t <= sum(i < K for i in owned) <= K-t
    key.extend((tuple(log), tuple(costs)))
    return tuple(key), tuple(chunks), tuple(owned), flags


def verify(t, w, c):
    groups = defaultdict(list)
    labels = {}
    flags = Counter()
    totals = Counter()
    for path in traces(w*c):
        key, chunks, owned, events = certificate(path, t, w, c)
        assert labels.setdefault(key, owned) == owned
        groups[key].append(chunks)
        flags.update(events)
        totals["paths"] += 1
    for key, members in groups.items():
        # Pair each walk with the next in its class in both orders.
        for i, first in enumerate(members):
            for delta in (1, -1):
                second = members[(i+delta) % len(members)]
                if first == second:
                    continue
                assert [u for u, _ in first] == [u for u, _ in second]
                pasted = [v for (use, x), (_, y) in zip(first, second)
                          for v in (x if use else y)]
                new = tuple(step for step, _ in pasted)
                assert [a for _, a in pasted] == [s[3] for s in geometry(new)[3]]
                again, _, owned, _ = certificate(new, t, w, c)
                assert key == again and labels[key] == owned
                totals["wide" if key[0] else "narrow"] += 1
                if all(tuple(bit for _, v in z for bit in v) != tuple(pasted)
                       for z in (first, second)):
                    totals["new path"] += 1
                lengths = [sum(len(v) for _, v in z) for z in (first, second)]
                if lengths[0] != lengths[1]:
                    totals["unequal lengths"] += 1
    print((t,w,c), dict(totals), dict(flags))
    return totals, flags


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    data = [verify(*params) for params in [(1,2,2), (2,2,2), (1,3,1)]]
    assert all(sum(counts[k] for counts, _ in data)
               for k in ("wide", "narrow", "unequal lengths", "new path"))
    assert len(set().union(*(set(events) for _, events in data))) == 5
