"""Finite audits of the flag lemma. Only face incidences and lattice coordinates."""
from itertools import combinations
from math import comb


def pairs(a):
    return set(combinations(sorted(a), 2))


def subsets(a):
    for j in range(len(a)+1):
        for r in combinations(a, j):
            yield frozenset(r)


def graph_faces(n):
    """Check all faces obtained by setting any subset of products to zero."""
    bits = tuple(range(n))
    fields = sorted(pairs(bits))
    actions = 0
    words = [(w, pairs(w)) for w in subsets(bits)]
    for available in subsets(fields):
        vertices = [w for w, support in words if support <= available]
        assert len(vertices) >= 1+n+len(available)
        for i in bits:
            nbr = {j for j in bits if tuple(sorted((i, j))) in available}
            inner = pairs(nbr) & available
            smaller = available - inner - {e for e in available if i in e}
            base = {w for w, support in words if i not in w and support <= smaller}
            apices = {frozenset((i, j)) for j in nbr}
            apices |= {frozenset((i, j, k)) for j, k in inner}
            tight = set()
            for w in vertices:
                t = len(nbr & w)
                value = int(i in w)*(t-1) - comb(t, 2)
                assert value <= 0
                if not value:
                    tight.add(w)
            assert tight == base | apices
            # Delete i. In the displayed order each column has a fresh unit
            # coordinate and later pivots vanish on it, so determinant is +1.
            columns = [frozenset([j]) for j in bits if j != i]
            columns += list(map(frozenset, sorted(smaller)))
            columns += sorted(apices, key=lambda w: (len(w), sorted(w)))
            assert len(columns) == n-1+len(available)
            assert all(w in tight for w in columns)
            coords = [frozenset([j]) for j in bits if j != i]
            coords += list(map(frozenset, sorted(smaller)))
            coords += [w if len(w) == 2 else w-{i} for w in columns[len(coords):]]
            assert len(set(coords)) == len(columns)
            for j, col in enumerate(columns):
                assert coords[j] <= col
                assert not any(t <= col for t in coords[j+1:])
            actions += 1
    print(f"n={n} product faces={2**len(fields)} pivot facets={actions}")


def triangles(n):
    """Binary independence and the invisible segment on each labelled triple."""
    fields = sorted(pairs(range(n)))
    def label(w):
        return sum(1 << i for i in w) + sum(
            1 << (n+j) for j, e in enumerate(fields) if set(e) <= w)
    labels = [label(w) for w in subsets(tuple(range(n)))]
    assert len({a ^ b for a, b in combinations(labels, 2)}) == comb(len(labels), 2)
    count = 0
    for a, b, c in combinations(labels, 3):
        assert len({a ^ b, a ^ c, b ^ c, 0}) == 4
        count += 1
    # Scores of the three labels in the local quotient plane.
    for scores, expected in [((0, 0, 0), 0), ((1, 1, 0), 2),
                             ((1, 0, 1), -1), ((0, 1, 1), -1),
                             ((2, 0, 1), 0), ((0, 2, 1), 0)]:
        a, b, c = scores
        assert a+b-2*c == expected
    print(f"n={n} triangles={count} exposed-side and internal fixtures passed")


if __name__ == "__main__":
    for n in range(1, 6):
        graph_faces(n)
    for n in range(2, 8):
        triangles(n)
