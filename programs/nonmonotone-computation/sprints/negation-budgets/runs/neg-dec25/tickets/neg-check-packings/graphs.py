"""Exhaust small simple-graph cuts after label selection and uneven replacement."""

from fractions import Fraction
from itertools import combinations


def pair(x, y):
    assert x != y
    return (x, y) if x < y else (y, x)


def labels(group, steps, kept):
    # Group is an elementary abelian 2-group, with a 2-by-2 label torus.
    # Keep all four labels as vertices, even for unselected movements.
    edges = set()
    for g in group:
        for i in range(4):
            x, y = divmod(i, 2)
            for a in (0, 1):
                for sign in (-1, 1):
                    for j in (2*((x+sign*(y+a)) % 2)+y, 2*x+(y+sign*(x+a)) % 2):
                        if j != i:
                            edges.add(pair(4*g+i, 4*g+j))
            if i in kept and steps[i]:
                assert g ^ steps[i] in group
                edges.add(pair(4*g+i, 4*(g ^ steps[i])+i))
    return edges


def inside(edges, part):
    return {pair(part.index(x), part.index(y)) for x, y in edges if x in part and y in part}


def replace(edges, blocks, part):
    old = set(part)
    lifted = {pair(x, y) for i in part for x, y in combinations(blocks[i], 2)}
    for i, j in edges:
        if i in old and j in old:
            lifted.update(pair(x, y) for x in blocks[i] for y in blocks[j])
    return lifted


def expansion(vertices, edges):
    n = len(vertices)
    nbr = [0] * n
    for i, j in edges:
        x, y = vertices.index(i), vertices.index(j)
        nbr[x] |= 1 << y
        nbr[y] |= 1 << x
    # Exactly one shore of every nontrivial cut omits the last vertex.
    counts = [0] * (1 << (n-1))
    best = n, 1
    for x in range(1, len(counts)):
        m = x & (x-1)
        j = (m ^ x).bit_length()-1
        d = counts[m] + nbr[j].bit_count() - 2*(m & nbr[j]).bit_count()
        counts[x] = d
        s = min(x.bit_count(), n-x.bit_count())
        if d * best[1] < best[0] * s:
            best = d, s
    return Fraction(*best), len(counts)-1


def transverse():
    # The two partitions into cosets cross. The movement labels repeat.
    steps = (1, 1, 2, 2)
    whole = labels(range(4), steps, range(4))
    all_vertices = list(range(16))
    gap, tests = expansion(all_vertices, whole)
    assert gap > 0
    for a, b in ((1, 2), (2, 1)):
        panels = []
        selected = [i for i, shift in enumerate(steps) if shift == a]
        for g in (0, b):
            coset = [g, g ^ a]
            chosen = [4*y+i for y in coset for i in range(4)]
            core = labels(coset, steps, selected)
            assert core <= whole
            h, count = expansion(chosen, core)
            tests += count
            assert h > 0
            panels.append(inside(core, chosen))
        assert panels[0] == panels[1]
    return tests


def exact_orders():
    steps = (1, 1, 0, 0)
    whole = labels(range(2), steps, range(4))
    small = labels(range(2), steps, [2, 3])
    assert small <= whole
    blocks = [[2*i, 2*i+1] for i in range(8)]
    blocks[0].append(16)
    host = replace(whole, blocks, range(8))
    tests = 0
    for v in range(5, 18):  # ceil(log2 17) to 17
        if v <= 8:
            base = small
            parts = [list(range(4)), list(range(4, 8))]
        else:
            base = whole
            parts = [list(range(8))]
        copies = []
        used = set()
        for part in parts:
            take = {i: [blocks[i][0]] for i in part}
            extras = [(i, blocks[i][j]) for j in (1, 2) for i in part if j < len(blocks[i])]
            for i, x in extras[:v-len(part)]:
                take[i].append(x)
            vertices = [x for i in part for x in take[i]]
            assert len(vertices) == v and not used.intersection(vertices)
            used.update(vertices)
            sub = replace(base, take, part)
            assert sub <= host
            copies.append(inside(sub, vertices))
            hb, _ = expansion(part, {e for e in base if set(e) <= set(part)})
            h, count = expansion(vertices, sub)
            assert h >= min(1, hb) / max(map(len, take.values()))
            tests += count
        assert all(x == copies[0] for x in copies)
        assert len(used) >= 9
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    print("crossing coset and exact-order cuts", transverse(), exact_orders())
