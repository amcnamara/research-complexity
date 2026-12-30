"""Exact separation checks on fixed small digraphs, including a sharp threshold."""

from itertools import product
from math import inf

LEFT, RIGHT, DELETED = range(3)


def table(k, n, arcs):
    """Return minimum hidden cost for each feasible terminal trace."""
    table_min = {}
    for state in product(range(3), repeat=n):
        if any(state[i] == LEFT and state[j] == RIGHT for i, j in arcs):
            continue
        trace = state[:k]
        cost = state[k:].count(DELETED)
        table_min[trace] = min(table_min.get(trace, inf), cost)
    return table_min


def query(tab, a, b, costs):
    """Allow terminal deletions. Charge all costs in half units."""
    scores = {}
    for trace, hidden in tab.items():
        if any(t == RIGHT and a >> i & 1 or t == LEFT and b >> i & 1
               for i, t in enumerate(trace)):
            continue
        scores[trace] = 2 * hidden + sum(
            c for t, c in zip(trace, costs) if t == DELETED)
    return scores


def near(scores, delta):
    cap = min(scores.values()) + delta
    return {x: c for x, c in scores.items() if c <= cap}


def clone_table(k, tab, r):
    """Price r copies via the all-or-none reduction on whole groups."""
    out = {}
    for trace in product(range(3), repeat=k):
        a = sum(1 << i for i, t in enumerate(trace) if t != RIGHT)
        b = sum(1 << i for i, t in enumerate(trace) if t != LEFT)
        out[trace] = min(query(tab, a, b, [2 * r] * k).values())
    return out


def check_transfer():
    # Two parallel paths 0 -> 1 and a path 1 -> 2 -> 0 with a cycle.
    # Keep just one internal label of the longer 1 -> 2 segment.
    base = [(2, 0), (1, 3), (3, 4), (4, 2)]
    g = table(3, 7, base + [(0, 5), (5, 1), (0, 6), (6, 1)])
    h = table(3, 4, [(2, 0), (1, 3), (3, 2), (0, 1)])
    assert clone_table(3, g, 2) == clone_table(3, h, 2)
    assert g != h
    checked = 0
    for a, b in product(range(8), repeat=2):
        for costs in product(range(3), repeat=3):
            x, y = query(g, a, b, costs), query(h, a, b, costs)
            assert near(x, 1) == near(y, 1)
            checked += 1
    print(f"{checked} priced requests preserve all traces within 1/2")


def check_threshold():
    # With r parallel relays the smaller torso can drop all of them.
    for r in (1, 2, 3):
        arcs = [(0, i) for i in range(2, r + 2)] + [
            (i, 1) for i in range(2, r + 2)]
        g, h = table(2, r + 2, arcs), table(2, 2, [(0, 1)])
        assert clone_table(2, g, r) == clone_table(2, h, r)
        assert clone_table(2, g, r + 1) != clone_table(2, h, r + 1)
        x, y = (query(tab, 1, 2, [2, 2]) for tab in (g, h))
        assert (LEFT, RIGHT) in near(x, 2 * (r - 1))
        assert (LEFT, RIGHT) not in y
    print("Threshold losses verified for 1, 2, 3 relays")


if __name__ == "__main__":
    check_transfer()
    check_threshold()
