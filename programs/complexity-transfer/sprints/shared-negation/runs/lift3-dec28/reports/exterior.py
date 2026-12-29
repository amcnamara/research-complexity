"""Finite controls for a parity region, a shared tree and exterior padding."""

from itertools import combinations, product


def family(domain):
    for size in range(len(domain) + 1):
        yield from map(frozenset, combinations(domain, size))


def prune(stars, lists, extra):
    """On the fixed test, tabulate the partial assignments at every round."""
    domains = set().union(*(set(family(s)) for s in stars + extra))
    table = {d: {row for row in family(d)
                 if all(not s <= d or row & s in allowed
                        for s, allowed in zip(stars, lists))}
             for d in domains}
    while True:
        nxt = {d: set(rows) for d, rows in table.items()}
        for d, rows in table.items():
            for big, ext in table.items():
                if d < big:
                    nxt[d].intersection_update(row & d for row in ext)
                    nxt[big].intersection_update(row for row in ext if row & d in rows)
        if nxt == table:
            return [table[s] for s in stars]
        table = nxt


def fixture(length, answers):
    m = len(answers)
    junction = 4 + length
    edges = list(combinations(range(4), 2)) + [(0, 4)]
    edges += [(i, i + 1) for i in range(4, junction)]
    edges += [(junction, junction + j + 1) for j in range(m)]
    stars = [frozenset(i for i, e in enumerate(edges) if v in e)
             for v in range(junction + m + 1)]
    allowed = [{row for row in family(s) if len(row) % 2 == int(v == 0)}
               for v, s in enumerate(stars[:4])]
    # The active choice at the request vertex is the bridge alone.
    allowed[0] = {row for row in allowed[0] if 6 not in row} | {frozenset({6})}
    allowed.extend({frozenset(), s} for s in stars[4:junction + 1])
    allowed.extend(({frozenset(), s} if ok else {frozenset()})
                   for s, ok in zip(stars[junction + 1:], answers))
    return stars, allowed, junction


def check(length, answers, broad):
    stars, allowed, j = fixture(length, answers)
    extra = [stars[j] | stars[-1]] if broad else []
    trimmed = prune(stars, allowed, extra)
    assert prune(stars, trimmed, extra) == trimmed
    assert all(trimmed)
    # The zero mode persists without any successful active assignment.
    assert all(frozenset() in rows for rows in trimmed[4:])
    assert all({x for x in allowed[i] if 6 not in x} <= trimmed[i] for i in range(4))
    guard = all(x == y for x, y in zip(trimmed[:j + 1], allowed[:j + 1]))
    # A disabled leaf makes local propagation delete the entire active tree.
    assert guard == all(answers)
    if not guard:
        assert all(stars[v] not in trimmed[v] for v in range(4, j + 1))
    return int(not guard)


def offsets():
    count = 0
    for order in range(2, 7):
        for graph in (list(combinations(range(order), 2)),
                      [(i, i + 1) for i in range(order - 1)]):
            if order > 5 and len(graph) > order:
                continue
            deg = [0] * order
            weights = [order]
            for i, j in graph:
                deg[i] += 1
                deg[j] += 1
                weights.append(sum(2 ** x for x in deg))
            for goal in range(weights[0], weights[-1] + 1):
                found = min(x for x in weights if x >= goal)
                assert goal <= found <= goal + 15
                count += 1
    return count


if __name__ == "__main__":
    outcomes = [check(d, flags, wide) for d in range(1, 5)
                for m in range(1, 4) for flags in product((0, 1), repeat=m)
                for wide in (True, False)]
    print("cases", len(outcomes), "lost active tree", sum(outcomes),
          "padding targets", offsets())
