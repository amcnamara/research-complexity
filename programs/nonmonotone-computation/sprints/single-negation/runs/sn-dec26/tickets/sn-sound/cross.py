"""Check the one-sided count with arbitrary overlap and the square extraction."""
from itertools import combinations, product


def square(outgoing, degree):
    """Outgoing masks include self and can be asymmetric."""
    left = set(range(len(outgoing)))
    pick = []
    while left:
        incoming = {i: {j for j in left if i in outgoing[j]} for i in left}
        i = min(left, key=lambda x: (len(incoming[x]), x))
        assert len(incoming[i]) <= degree
        pick.append(i)
        assert i in outgoing[i]
        left -= (outgoing[i] | incoming[i])
    assert len(outgoing) <= 2 * degree * len(pick)
    assert all((i == j) == (j in outgoing[i]) for i in pick for j in pick)
    return pick


def digraphs(n):
    arcs = [(i, j) for i in range(n) for j in range(n) if i != j]
    for mask in range(1 << len(arcs)):
        out = [{i} for i in range(n)]
        for b, (i, j) in enumerate(arcs):
            if mask & (1 << b):
                out[i].add(j)
        square(out, max(map(len, out)))
    return 1 << len(arcs)


def subsets(n):
    return [frozenset(i for i in range(n) if z & (1 << i)) for z in range(1 << n)]


def ports():
    # Endpoints in row-major order on the 2 by 2 grid.
    edges = ((0, 1), (2, 3), (0, 2), (1, 3))
    words = list(product((0, 1), repeat=len(edges)))
    parts = subsets(4)
    whole = parts[-1]
    count = good = 0

    def reports(w, side):
        return {(e, w[e]) for e, (i, j) in enumerate(edges) if i in side or j in side}

    for inside in combinations(range(4), 2):
        inside = set(inside)
        cut = [b for b, (i, j) in enumerate(edges) if (i in inside) != (j in inside)]
        assert len(cut) >= 2
        for w in words:
            left = reports(w, inside)
            feasible = set()
            for v, exterior in product(words, parts):
                count += 1
                labels = left | reports(v, exterior)
                conflict = any((i, 0) in labels and (i, 1) in labels for i in range(len(edges)))
                if conflict or inside | exterior != whole:
                    continue
                good += 1
                assert all(w[e] == v[e] for e in cut)
                feasible.add(v)
            assert len(feasible) == 1 << (len(edges) - len(cut))

    # A genuine all-one rectangle on duplicated orientations. Its diagonal has
    # no conflict. Any unequal pair supplies both reports at some edge.
    assert all((len(reports(w, whole) | reports(v, whole)) > len(edges)) ==
               (w != v) for w in words for v in words)
    return count, good


def marker_fibres(n):
    all_sets = subsets(n)
    full = all_sets[-1]
    pairs = [(a, b) for a, b in product(all_sets, repeat=2) if a | b == full]
    count = lost = 0
    for (a, b), (c, e) in product(pairs, repeat=2):
        if a == c:
            count += 1
            assert a | e == c | b == full
        elif a | e != full:
            lost += 1
    assert lost > 0
    return count, lost


def main():
    print("reflexive digraphs", sum(digraphs(i) for i in range(1, 5)))
    print("directed splices, occupied conflict-free", *ports())
    print("equal-inside pairs, lost banks without grouping", *marker_fibres(6))


if __name__ == "__main__":
    main()
