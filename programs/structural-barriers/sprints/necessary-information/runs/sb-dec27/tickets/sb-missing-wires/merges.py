"""Two small adversarial graphs. Test union ranks and skipped predictions."""

from collections import Counter
from functools import cache
from itertools import product

from diagrams import Graph


def small(blind):
    g = Graph(2)

    @cache
    def discard(wires, answer):
        if not wires:
            return answer
        dest = discard(wires[1:], answer)
        return g.gate(4+wires[0], dest, dest)

    def address(j, bits):
        if j < 4:
            return g.gate(j, address(j+1, bits), address(j+1, bits+(1 << j)))
        x, i = bits % 4, bits // 4
        if x != i or blind:
            return discard(tuple(a for a in range(4) if a != i), 0)
        after = ((2, 3), (0, 2, 3), (1, 3), (2, 1))[i]
        return g.gate(4+i, discard(after, 0), discard(after, 1))

    g.start = address(0, 0)
    g.audit(1)
    return g


def trial(g, blind):
    union = {g.start: 0}
    for v in reversed(range(2, g.start+1)):
        if v not in union:
            continue
        j, a, b = g.nodes[v]
        assert not union[v] >> j & 1
        for w in (a, b):
            union[w] = union.get(w, 0) | union[v] | (1 << j)
    if not blind:
        # Gate V[2] has predecessors with different numbers of table queries.
        a, b, c = [list(g.walk(i, i, 0)) for i in range(3)]
        assert a[5] == b[6] and g.nodes[a[5]][0] == 6
        assert union[a[5]] >> 4 == 0b0011
        # Gate V[3] also admits two different pasts at the same true depth.
        assert a[6] == c[6] and g.nodes[a[6]][0] == 7
        assert union[a[6]] >> 4 == 0b0111
    stats = Counter()
    for x, i, table in product(range(4), range(4), range(16)):
        path = tuple(g.walk(x, i, table))
        used = {g.nodes[v][0]-4 for v in path[4:-1]}
        assert path[-1] == ((not blind and x == i) & (table >> i))
        stats["query" if i in used else "skip"] += 1
        ranks = [union[v].bit_count() for v in path]
        assert ranks[0] == 0 and all(a < b for a, b in zip(ranks, ranks[1:]))
        assert len(set(range(9))-set(ranks)) <= 1
        if i not in used:
            assert path == tuple(g.walk(x, i, table ^ (1 << i)))
        if x != i:
            continue
        for phase in range(2):
            v = next(v for v in path[4:-1] if union[v].bit_count() % 2 == phase)
            actual = {g.nodes[w][0]-4 for w in path[path.index(v):-1]}
            assigned = (union[path[-1]] & ~union[v]) >> 4
            assert all(assigned >> j & 1 for j in actual)
            if i not in used:
                stats["absorbed" if assigned >> i & 1 else "unassigned"] += 1
                if not assigned >> i & 1:
                    other = (table >> i ^ 1) & 1
                    assert ((table >> i & 1) == path[-1]) != (other == path[-1])
    print("blind" if blind else "exact", dict(stats))
    return stats


def run():
    good, blind = small(False), small(True)
    a, b = trial(good, False), trial(blind, True)
    assert a["query"] and a["skip"] and b["absorbed"] and b["unassigned"]
    wins = []
    for x, i, table in product(range(4), range(4), range(16)):
        expected = (x == i) & (table >> i)
        wins.append(sum(g.test(1, x, i, table)[0] == expected for g in (good, good, blind)))
    assert min(wins) == 2
    print("minimum correct seeds", min(wins), "of 3")


if __name__ == "__main__":
    run()
