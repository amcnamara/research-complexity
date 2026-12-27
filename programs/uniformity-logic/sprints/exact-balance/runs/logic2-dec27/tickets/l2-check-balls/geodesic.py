"""Exhaust the geodesic obstruction using just the cycles covering the test edges."""
from collections import Counter
from itertools import product


def attachments(n, assigned=()):
    # Positions 1,...,n-1 have one additional neighbour, or a private new leaf.
    # Occurrences of a single neighbour must lie within two positions.
    if len(assigned) == n - 1:
        yield (None,) + assigned
        return
    for u in sorted(set(assigned[-2:])):
        if u not in assigned[:-2]:
            yield from attachments(n, assigned + (u,))
    yield from attachments(n, assigned + (1 + max(assigned, default=n),))


def segments(c):
    cycle = c + c[:3]
    # The triangle has no simple path of length three.
    return {min(p, p[::-1]) for i in range(len(c))
            if len(set(p := cycle[i:i+4])) == 4}


def add_cycle(n, adj, paths, c):
    assert 3 <= len(c) <= 5 and len(set(c)) == len(c)
    used = segments(c)
    if not paths.isdisjoint(used):
        return None
    a = [s.copy() for s in adj]
    if max(c) == len(a):
        a.append(set())
    for u, v in zip(c, c[1:] + c[:1]):
        a[u].add(v)
        a[v].add(u)
        if max(len(a[u]), len(a[v])) > 3:
            return None
    # Keep only graphs in which 0,...,n is still geodesic.
    seen = {0}
    for _ in range(n - 1):
        seen |= {v for u in seen for v in a[u]}
        if n in seen:
            return None
    return a, paths | used


def covers(n, y, a, paths, need):
    if not need:
        yield a
        return
    i, *rest = need
    u, v = y[i], y[i + 1]
    head = (u, i, i + 1)
    if u == v:
        opts = [head]
    else:
        # Length four, or length five with the fifth vertex off path.
        # This vertex can be a known attachment, an earlier fifth vertex,
        # or one fresh vertex. All other identities are immaterial.
        base = head + (v,)
        opts = [base] + [base + (z,) for z in range(n + 1, len(a) + 1) if z not in base]
    for c in opts:
        trial = add_cycle(n, a, paths, c)
        if trial:
            yield from covers(n, y, *trial, rest)


def count(n):
    # Test e_2 through e_(n-3), with two exterior edges at each end.
    # Decide exactly which two-edge intervals have a cycle, from the centre
    # 2 through n-2. Where two such cycles suffice, drop all other witnesses.
    patterns = [dict(enumerate(bits, 2)) for bits in product((0, 1), repeat=n-3)
                if all(i or j for i, j in zip(bits, bits[1:]))]
    stat = Counter(patterns=len(patterns))
    first = None
    for y in attachments(n):
        stat['partitions'] += 1
        graph = [set() for _ in range(max(y[1:]) + 1)]
        for i, j in [*(zip(range(n), range(1, n + 1))), *enumerate(y[1:], 1)]:
            graph[i].add(j)
            graph[j].add(i)
        for bits in patterns:
            a, paths = graph, set()
            for i, present in bits.items():
                if not present:
                    continue
                u, v = y[i-1], y[i+1]
                cycle = (i-1, i, i+1, v) + (() if u == v else (u,))
                trial = add_cycle(n, a, paths, cycle)
                if not trial:
                    break
                a, paths = trial
            else:
                stat['before_singles'] += 1
                need = [i for i in range(2, n-2) if bits[i] + bits[i+1] == 1]
                for witness in covers(n, y, a, paths, need):
                    stat['surviving'] += 1
                    if first is None:
                        first = sorted((i,j) for i, row in enumerate(witness)
                                       for j in row if i < j and j > n)
    print('length', n, dict(stat), 'example off-path edges', first)
    return stat['surviving']


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    assert count(9) > 0   # Positive control with five consecutive double edges.
    assert count(10) == 0
    assert count(11) == 0
