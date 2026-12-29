"""Finite replay of the odd-count extension. All tables are synthetic."""
from collections import Counter
from itertools import permutations
from random import Random

totals = Counter()
rng = Random(4)


def rows(edges, half):
    """One observed row gives both proposals. Missing ports point to self."""
    succ = list(range(2*half))
    pred = list(range(2*half))
    assert len(set(edges.values())) == len(edges)
    for u, v in edges.items():
        succ[u] = v
        pred[v] = u
    assert pred[0] == 0 != succ[0] and pred[succ[0]] == 0
    assert all(pred[succ[u]] == u or succ[pred[u]] == u for u in range(len(succ)))
    return list(zip(succ, pred))


def verify(table, r, colour):
    ends = []
    for i, (s, p) in enumerate(table):
        incoming = table[p][0] == i
        outgoing = table[s][1] == i
        if i and incoming != outgoing:
            ends.append(i)
    assert len(ends) == r and all((i >= len(table)//2) == colour for i in ends)


def retained(original, changed, probes):
    assert all(original[v] == changed[v] for v in probes)


def join_loops(graph, free, pairs):
    assert len(free) >= 2*pairs
    for i in range(pairs):
        x, y = free[2*i:2*i+2]
        assert graph[x] == x and graph[y] == y
        graph[x] = y
        del graph[y]


def red(graph, active, spare, probes, ends, r, d):
    h = active[0]
    assert len(active) == 4*d
    assert len(ends) in (1, 3)
    assert len(probes) <= (d if len(ends) == 1 else 2*d)
    changed = graph.copy()
    free = sorted(set(spare) - probes)
    wanted = (r-len(ends))//2
    pairs = min(wanted, len(free)//2)
    join_loops(changed, free, pairs)
    wanted -= pairs
    arcs = [(u, v) for u, v in graph.items()
            if u in active and not {u, v} & (ends | probes)]
    b = len(set(active) & probes)
    slack = 2 if len(ends) == 1 else 1
    assert len(arcs) + 2*b + slack >= 4*d
    assert 3*wanted <= len(arcs) + 1
    if wanted:
        totals['active repairs, ' + ('single' if len(ends) == 1 else 'joint')] += 1
    while wanted:
        old_size = len(arcs)
        move = next(((u, v) for u, v in arcs if u != v), None)
        if move is None:
            x, y = arcs[0][0], arcs[1][0]
            join_loops(changed, [x, y], 1)
            totals['joined active loops'] += 1
        else:
            x, y = move
            del changed[x]
            totals['cut active edges'] += 1
        arcs = [(u, v) for u, v in arcs if not {u, v} & {x, y}]
        assert 1 <= old_size - len(arcs) <= 3
        wanted -= 1
    tab = rows(changed, h)
    verify(tab, r, True)
    retained(rows(graph, h), tab, probes)
    return tab


def exercise(active, order, t, probe, r, d, exhaustive):
    h = active[0]
    spare = range(h + len(active), h + len(active) + r - 1)
    g = {i: i for i in range(2*h) if i not in active}
    g[0] = h
    g.update(zip((i for i in active if i != t), order, strict=True))
    original = rows(g, h)
    verify(original, 1, True)
    red(g, active, spare, probe, {t}, r, d)
    totals['one history'] += 1
    if t not in probe:
        blue = sorted(set(range(1, h)) - probe)
        g2 = g.copy()
        del g2[blue[0]]
        g2[t] = blue[0]
        join_loops(g2, blue[1:], (r-1)//2)
        tab = rows(g2, h)
        verify(tab, r, False)
        retained(original, tab, probe)
        totals['blue alternatives'] += 1
    for x in active:
        if x == t:
            continue
        y = g[x]
        if y in (x, t):
            totals['special exchanges'] += 1
            continue
        joint = g.copy()
        del joint[x]
        other = {**joint, t: y}
        second = rows(other, h)
        verify(second, 1, True)
        # The two lists read their own sinks and miss both changed records.
        choices = sorted(set(range(2*h)) - {x, t, y})
        if not exhaustive and rng.randrange(2) and len(spare) >= 2*(d-1):
            extras = rng.sample(spare, 2*(d-1))
        else:
            extras = rng.sample(choices, 2*(d-1))
        left = {t, *extras[:d-1]}
        right = {x, *extras[d-1:]}
        tab = red(joint, active, spare, left | right, {x, t, y}, r, d)
        retained(original, tab, left)
        retained(second, tab, right)
        totals['two histories'] += 1


def replay():
    # All four-active controls, all single probes and both odd counts
    # fitting a half of eight vertices. At depth one the two lists are forced.
    for r in (3, 5):
        for t in range(8, 12):
            for order in permutations(range(9, 12)):
                for u in range(16):
                    exercise(range(8, 12), order, t, {u}, r, 1, True)
    # Sample tight budgets, also cases in which all active cycles are loops.
    for d in (2, 3, 4, 5, 7):
        h = 1 << (4*d + 1).bit_length()
        active = range(h, h+4*d)
        for r in sorted({3, h-4*d+1}):
            spare = range(h+4*d, h+4*d+r-1)
            for trial in range(48):
                t = rng.choice(active) if trial % 3 else h
                order = list(active[1:])
                if trial % 3:
                    rng.shuffle(order)
                probe = set(rng.sample(spare if trial % 2 and len(spare) >= d
                                       else range(2*h), d))
                exercise(active, order, t, probe, r, d, False)
    for name, count in sorted(totals.items()):
        assert count > 0
        print(name, count)
    assert totals['active repairs, joint'] and totals['joined active loops']


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    replay()
