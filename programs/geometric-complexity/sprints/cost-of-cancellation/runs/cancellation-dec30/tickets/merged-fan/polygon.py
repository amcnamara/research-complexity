"""Exact tied-price and adjacency controls for the two-by-two matching segment."""

from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def winners(points, w):
    scores = [dot(x, w) for x in points]
    best = max(scores)
    return {x for x, score in zip(points, scores) if score == best}


def check(p):
    m = 2**p
    matching = ((1, 0, 0, 1), (0, 1, 1, 0))
    polygon = tuple((i, (m-1)*i-i*i, 0, 0) for i in range(m+1))
    prism = {add(a, q): (a, q) for a, q in product(matching, polygon)}
    assert len(prism) == 2*(m+1)
    edges = set()

    def test(w, a_set, q_set):
        assert winners(matching, w) == a_set
        assert winners(polygon, w) == q_set
        face = winners(prism, w)
        assert {prism[v] for v in face} == set(product(a_set, q_set))
        if len(face) == 2:
            edges.add(frozenset(face))

    both = set(matching)
    for j, q in enumerate(polygon):
        u = 2*j-m+1
        test((u, 1, u, 1), both, {q})
        if j < m:
            test((u+1, 1, u+1, 1), both, {q, polygon[j+1]})
            for sign in (-1, 1):
                test((u+1, 1, u+1, 1+sign), {matching[sign < 0]}, {q, polygon[j+1]})
    # The closing polygon edge lies on the negative row diagonal.
    for sign in (-1, 1):
        test((-1, -1, -1, -1+sign), {matching[sign < 0]}, {polygon[0], polygon[m]})
    assert len(edges) == 3*(m+1)
    assert all(sum(v in e for e in edges) == 3 for v in prism)
    surviving = [frozenset(prism[v][0] for v in e) for e in edges
                 if len({prism[v][0] for v in e}) == 2]
    assert len(surviving) == m+1 and set(surviving) == {frozenset(matching)}

    test((0, 0, 0, 0), both, set(polygon))
    test((1, 1, 0, 0), both, {polygon[m//2]})
    test((-1, -1, 0, 0), both, {polygon[0], polygon[m]})
    for points, length in [(polygon, m), (prism, m+1), (matching, 1)]:
        face = winners(points, (-1, -1, 0, 0))
        assert max(v[0] for v in face) - min(v[0] for v in face) == length
    assert {q[2:] for q in polygon} == {(0, 0)}
    assert len({a[2:] for a in matching}) == 2
    assert {sum(a[:2]) for a in matching} == {1}
    return len(edges), len(surviving)


if __name__ == "__main__":
    counts = [check(p) for p in range(1, 8)]
    print("prism edges, visible witnesses per polygon:", counts)
