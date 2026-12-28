"""Independent overlap and finite closure checks for the fifteen selector rows.

The signed triples are transcribed from the table. Use no graph generator.
For a closed row build the whole reduced walk tree first, then quotient it.
"""

from collections import Counter
from itertools import permutations, product

rows = [
    ("11111122", (1, 1, 1, -1, -1, -1, 2, 3, -2)),
    ("11223344", (1, 2, -1, 3, 4, -3, 5, 6, -5)),
    ("11223443", (1, 2, -1, 3, 4, 5, -5, -4, -3)),
    ("11223443", (1, 2, -1, 3, 4, 5, -5, 6, -3)),
    ("11233442", (1, 2, 3, -3, 4, 5, -5, 6, -1)),
    ("12111222", (1, 1, 2, -1, 2, 3, 2, -3, -3)),
    ("12212121", (1, 2, 1, -2, -1, -2, 3, -1, 3)),
    ("12212121", (1, 2, 1, -2, -1, 3, 3, -1, -2)),
    ("12212121", (1, 2, 1, -2, 3, -2, -3, -1, -3)),
    ("12212121", (1, 2, 3, -2, -3, 1, 3, -1, -2)),
    ("12212134", (1, 2, 1, -2, -1, -2, 3, 4, 5)),
    ("12234143", (1, 2, 3, 4, 5, 1, -5, 6, -2)),
    ("12343456", (1, 2, 3, 4, 2, 5, 6, 7, 8)),
    ("12344356", (1, 2, 3, 4, -2, 5, 6, 7, 8)),
    ("12345678", (1, 2, 3, 4, 5, 6, 7, 8, 9)),
]
arms = [(0, i, i+1, 1) for i in (2, 4, 6)]
closed = {1, 6, 7, 9, 10}


def diagram(p, w):
    states = {s: {} for s in p}
    local = [{} for _ in p]
    for j, path in enumerate(arms):
        for i, (a, b) in enumerate(zip(path, path[1:])):
            edge = w[3*j+i]
            for x, y, step in ((a, b, edge), (b, a, -edge)):
                assert step not in local[x]
                local[x][step] = y
                assert states[p[x]].setdefault(step, p[y]) == p[y]
    assert all(len(t) <= 3 for t in states.values())
    return states, local


def closure(p, w, states):
    assert min(Counter(p).values()) >= 2
    assert all(len(t) == 3 for t in states.values())
    # Indices label reduced words of length <= 8. Store both directions.
    state = [p[0]]
    adj = [{}]
    level = [0]
    for _ in range(8):
        nxt = []
        for x in level:
            for step, target in states[state[x]].items():
                if step not in adj[x]:
                    adj[x][step] = len(adj)
                    nxt.append(len(adj))
                    state.append(target)
                    adj.append({-step: x})
        level = nxt
    assert len(adj) == 766
    # Union by replacing class numbers, keeping early representatives.
    eq = list(range(len(adj)))

    def join(x, y):
        a, b = sorted((eq[x], eq[y]))
        assert state[a] == state[b]
        if a == b:
            return False
        eq[:] = [a if z == b else z for z in eq]
        return True

    # Apply the active triple equations at every copy through depth 5.
    for root in range(94):
        if state[root] == p[0]:
            ends = []
            for j in (0, 3, 6):
                x = root
                for step in w[j:j+3]:
                    x = adj[x][step]
                ends.append(x)
            join(ends[0], ends[1])
            join(ends[1], ends[2])
    while True:
        transition = {}
        changed = False
        for x, edges in enumerate(adj):
            for k, y in edges.items():
                other = transition.setdefault((eq[x], k), y)
                if join(y, other):
                    changed = True
        if not changed:
            break
    assert len(transition) == 3*len(set(eq))
    return len(set(eq))


def overlaps(i, p, local):
    # Seed any possible overlap of distinct copies. Propagate only the
    # identifications forced by identical signed incidences at a shared role.
    answers = set()
    for x, y in permutations(range(8), 2):
        if p[x] != p[y]:
            continue
        seen = {(x, y)}
        stack = list(seen)
        while stack:
            u, v = stack.pop()
            for s in local[u].keys() & local[v].keys():
                pair = local[u][s], local[v][s]
                if pair not in seen:
                    seen.add(pair)
                    stack.append(pair)
        assert all(p[u] == p[v] for u, v in seen)
        assert len(dict(seen)) == len({v for _, v in seen}) == len(seen)
        assert all(u != v for u, v in seen)
        if i in (2, 4, 5):
            assert seen & {(0, 1), (1, 0)}
        elif i == 3:
            assert {(0, 1), (1, 0)} <= seen
        elif i == 11:
            assert {u for u, _ in seen} == {0, 1, 2, 3, 4, 5}
        elif i == 12:
            assert seen & {(0, 5), (5, 0)}
        elif i == 8:
            order = [5, 4, 0, 2, 3, 1, 7, 6]
            offsets = {(order.index(u)-order.index(v))//2 for u, v in seen}
            assert len(offsets) == 1
            z, = offsets
            assert 1 <= abs(z) <= 3 and len(seen) == 2*(4-abs(z))
        else:
            assert i in (13, 14) and len(seen) == 2
            assert all((u ^ 1, v ^ 1) in seen for u, v in seen)
            assert len(local[x].keys() | local[y].keys()) == 3
        answers.add(frozenset(seen))
    return len(answers)


def eligibility():
    # Exhaust all activity and proposed choices on open intervals of 8 starts.
    # Ineligible positions may represent exclusions from earlier types.
    for gap in (1, 3):
        solutions = Counter()
        for a in product(range(3), repeat=8):
            if all((a[i] == 2) == (a[i] > 0 and 2 not in a[max(0, i-gap):i])
                   for i in range(8)):
                assert all(a[i] != 1 or 2 in a[max(0, i-gap):i] for i in range(8))
                solutions[tuple(t > 0 for t in a)] += 1
        assert len(solutions) == 256 and max(solutions.values()) == 1


if __name__ == "__main__":
    sizes = {}
    pairs = {}
    for i, (p, w) in enumerate(rows, 1):
        states, local = diagram(p, w)
        if i in closed:
            sizes[i] = closure(p, w, states)
        else:
            pairs[i] = overlaps(i, p, local)
    print("Closed image bounds", sizes)
    print("Minimal forced overlaps", pairs)
    eligibility()
    print("Eligible sets with unique solutions", 512)
