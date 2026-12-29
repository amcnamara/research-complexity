"""Independent finite checks for the forced endpoint statement. No input files."""

from collections import Counter
from itertools import product


def unary(f, m):
    """Every output is a constant or a literal of a single coordinate."""
    coordinates = [tuple(x >> i & 1 for x in range(1 << m)) for i in range(m)]
    allowed = {(b,) * len(f) for b in (0, 1)}
    for bits in coordinates:
        allowed.add(bits)
        allowed.add(tuple(1 - b for b in bits))
    return all(tuple(y >> i & 1 for y in f) in allowed for i in range(m))


def audit(succ, pred):
    vertices = range(len(succ))
    red = set(range(len(succ) // 2, len(succ)))  # first bit is most significant
    edges = [(u, v) for u, v in product(vertices, repeat=2)
             if succ[u] == v and pred[v] == u]
    incoming = Counter(v for _, v in edges)
    outgoing = Counter(u for u, _ in edges)
    endpoints = {v for v in vertices if incoming[v] + outgoing[v] == 1}
    for v in vertices:
        assert outgoing[v] == (pred[succ[v]] == v)
        assert incoming[v] == (succ[pred[v]] == v)

    signed = sum(incoming[v] - outgoing[v] for v in red)
    cut = sum(u not in red and v in red for u, v in edges)
    cut -= sum(u in red and v not in red for u, v in edges)
    assert signed == cut
    assert len(red & endpoints) == signed + 2 * sum(outgoing[v] for v in red & endpoints)

    valid = pred[0] == 0 and succ[0] != 0 and pred[succ[0]] == 0
    witnesses = [{v for v in vertices if valid and v != 0 and (v in red) == bit
                  and ((pred[succ[v]] == v) != (succ[pred[v]] == v))}
                 for bit in (0, 1)]
    if not valid:
        assert witnesses == [set(), set()]
        return "invalid"
    others = endpoints - {0}
    assert outgoing[0] == 1 and incoming[0] == 0 and others
    assert witnesses == [others - red, others & red]
    assert sum(incoming[v] - outgoing[v] for v in others) == 1
    if others & red and others - red:
        assert all(witnesses)
        return f"mixed({signed})"
    bit = int(others <= red)
    assert signed == bit == len(red & endpoints) % 2
    assert bool(witnesses[1]) == bit and bool(witnesses[0]) != bit
    return ("blue", "red")[bit]


def exhaust(m):
    vertices = range(1 << m)
    maps = list(product(vertices, repeat=len(vertices)))
    local = {f for f in maps if unary(f, m)}
    counts, unary_counts = Counter(), Counter()
    for succ, pred in product(maps, repeat=2):
        result = audit(succ, pred)
        counts[result] += 1
        if succ in local and pred in local:
            unary_counts[result] += 1
    size = len(vertices)
    assert sum(counts.values()) == size ** (2 * size)
    assert sum(unary_counts.values()) == (2 + 2 * m) ** (2 * m)
    for group, totals in (("all", counts), ("unary", unary_counts)):
        print(m, group, sum(totals.values()), dict(sorted(totals.items())))


def components():
    # Two disjoint paths, a two-cycle (crossing in the red case), a loop
    # and an isolate. The first edge leaves 000.
    for colour, edges in (
        ("red", [(0, 4), (5, 6), (1, 7), (7, 1)]),
        ("blue", [(0, 1), (2, 3), (4, 5), (5, 4)]),
    ):
        succ, pred = list(range(8)), list(range(8))
        for u, v in edges:
            succ[u], pred[v] = v, u
        unused = sorted(set(range(8)) - {x for edge in edges for x in edge})
        loop, isolate = unused
        succ[isolate] = loop
        assert audit(succ, pred) == colour
    # A red sink plus a separate blue path. Both numerical tests say one,
    # although both colours have witnesses.
    assert audit((4, 2, 2, 3, 4, 5, 6, 7), (0, 1, 1, 3, 0, 5, 6, 7)) == "mixed(1)"
    print("Three-bit component controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the checks execute.")
    exhaust(1)
    exhaust(2)
    components()
