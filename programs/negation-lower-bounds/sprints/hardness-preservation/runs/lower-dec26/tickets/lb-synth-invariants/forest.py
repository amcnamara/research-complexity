"""Check the forest message identity on abstract bits, without the control graphs."""
from functools import reduce
from itertools import combinations, product
from operator import xor

VERTICES = tuple(range(6))
EDGES = [(0, 1), (0, 2), (0, 3), (1, 4), (4, 5), (2, 5), (3, 5)]
NEIGH = {i: tuple(j for j in VERTICES if tuple(sorted((i, j))) in EDGES)
         for i in VERTICES}
BIT = {i: {j: NEIGH[i].index(j) for j in NEIGH[i]} for i in VERTICES}


def disagreement(i, j, u, v):
    return u[BIT[i][j]] ^ v[BIT[j][i]]


def parity(bits):
    return reduce(xor, bits, 0)


def message(i, parent, v, good, options):
    """Return the OR of all candidate bits. Verify they really agree."""
    output = []
    for u in options[i]:
        terms = []
        for j in NEIGH[i]:
            if j == parent:
                terms.append(disagreement(i, j, u, v))
            elif j in good:
                terms.append(disagreement(i, j, u, good[j]))
            else:
                terms.append(message(j, i, u, good, options))
        output.append(parity(terms))
    assert len(set(output)) == 1
    return int(any(output))


def forests_on_parts():
    for count in range(len(VERTICES)+1):
        for bad in combinations(VERTICES, count):
            pieces = {i: {i} for i in bad}
            for i, j in EDGES:
                if i in bad and j in bad:
                    if pieces[i] == pieces[j]:
                        break
                    merged = pieces[i] | pieces[j]
                    for vertex in merged:
                        pieces[vertex] = merged
            else:
                yield bad, [i for i in bad if min(pieces[i]) == i]


def test():
    cases = 0
    forests = 0
    for signs in product((0, 1), repeat=len(VERTICES)):
        options = {i: [u for u in product((0, 1), repeat=len(NEIGH[i]))
                       if parity(u) == signs[i]] for i in VERTICES}
        for assignment in product(*options.values()):
            assert parity(disagreement(i, j, assignment[i], assignment[j])
                          for i, j in EDGES) == parity(signs)
            cases += 1
        for bad, roots in forests_on_parts():
            free = [i for i in VERTICES if i not in bad]
            for fixed in product(*(options[i] for i in free)):
                good = dict(zip(free, fixed))
                bits = [disagreement(i, j, good[i], good[j])
                        for i, j in EDGES if i in good and j in good]
                bits.extend(message(root, None, None, good, options) for root in roots)
                assert parity(bits) == parity(signs)
                forests += 1
    print("complete choices:", cases, "forest/selection tests:", forests)


if __name__ == "__main__":
    test()
