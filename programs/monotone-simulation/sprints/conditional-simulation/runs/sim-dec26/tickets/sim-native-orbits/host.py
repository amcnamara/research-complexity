"""Small finite truth tables for the labelled restrictions in support.md."""
from itertools import combinations, product
from math import comb


def pairs(items):
    return set(combinations(sorted(items), 2))


def subsets(items):
    for size in range(len(items) + 1):
        for chosen in combinations(items, size):
            yield set(chosen)


def five_vertices():
    """Every omitted edge set and every input, with all guards present."""
    vertices = set(range(5))
    edge_set = pairs(vertices)
    index = {edge: 1 << i for i, edge in enumerate(sorted(edge_set))}
    triangles = [sum(index[e] for e in pairs(t)) for t in combinations(vertices, 3)]
    cube = range(1 << len(index))
    target = [any(x & t == t for t in triangles) for x in cube]
    count = 0
    for omitted in subsets(edge_set):
        support = {a for edge in omitted for a in edge}
        mask = sum(index[e] for e in omitted)
        guards = []
        best = 0
        for chosen in subsets(support):
            guards.append(sum(index[e] for e in omitted & pairs(chosen)))
            exposed = {a for a in chosen if any(
                (min(a, b), max(a, b)) in omitted for b in support - chosen
            )}
            best = max(best, len(exposed))
        assert 2 * best >= len(support)
        for x in cube:
            fixed = x & ~mask
            assert target[x] == any(
                x & g == g and target[fixed | g] for g in guards
            )
            count += 1
    return count


def two_by_two(v):
    """The four links are in row order. No fixed link carries an input bit."""
    assert v in (9, 12)
    k = (v + 1) // 2
    c = k - 2
    core = range(c)
    leaves = range(c, c + 4)
    spare = range(c + 4, v)
    index = {e: 1 << i for i, e in enumerate(sorted(pairs(range(v))))}
    witnesses = [sum(index[e] for e in pairs(t)) for t in combinations(range(v), k)]
    fillers = list(product(core, spare))
    count = 0
    for centers in product(core, repeat=4):
        variable = list(zip(centers, leaves))
        fixed = pairs(core) | (set(product(core, leaves)) - set(variable))
        fixed |= {(c, c + 3), (c + 1, c + 2)}
        assert len(fixed) == comb(c, 2) + 4 * (c - 1) + 2
        assert not set(variable) & fixed
        assert len(set(variable)) == 4
        for x in range(16):
            # The two perfect matchings are the diagonal and the antidiagonal.
            expected = x & 9 == 9 or x & 6 == 6
            present = {e for j, e in enumerate(variable) if x & (1 << j)}
            base = sum(index[e] for e in fixed | present)
            options = (subsets(fillers) if v == 9 else
                       (fillers[:i] for i in range(len(fillers) + 1)))
            for extra in options:
                graph = base | sum(index[e] for e in extra)
                assert graph.bit_count() == len(fixed) + len(extra) + x.bit_count()
                assert any(graph & q == q for q in witnesses) == expected
                count += 1
    return count


if __name__ == "__main__":
    print("Five vertices, omitted sets times inputs", five_vertices())
    for n in (9, 12):
        print(f"{n} vertices, center maps times subgraphs times fills", two_by_two(n))
