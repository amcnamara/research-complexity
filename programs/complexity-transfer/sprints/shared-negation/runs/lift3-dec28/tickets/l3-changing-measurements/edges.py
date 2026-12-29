"""Two directions with no restriction on the second one, including future
directions. Exercise the graph conversion on six and four edge cycles."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations
from operator import xor


def length(edges):
    for k in range(1, len(edges)+1):
        for group in combinations(edges, k):
            if reduce(xor, (u ^ v for u, v in group), 0) == 0:
                return k
    return None


def trace(order, aux, count):
    selected = []
    edges = {}
    dictionary = {0}
    for edge in order:
        u, v = edge
        a = u ^ v
        b = aux if aux is not None else u
        group = {0, a, b, a ^ b}
        shared = group & dictionary
        witness = next(((x, x ^ a) for x in shared if x ^ a in shared), None)
        if witness is None:
            selected.append(edge)
            dictionary |= group
            witness = (a, 0)
        else:
            count["without direct copy"] += a not in dictionary
            count["shared"] += 1
        assert set(witness) <= dictionary and witness[0] ^ witness[1] == a
        edges[a] = frozenset(witness)
    assert len(dictionary) <= 3*len(selected)+1
    assert len(set(edges.values())) == len(order)
    assert all(len(pair) == 2 for pair in edges.values())
    # Every simple cycle would sum to zero. Test the stronger statement
    # for all nonempty edge subsets below the shortest relation.
    bound = len(order)
    for k in range(1, bound):
        for sub in combinations(edges, k):
            odd = reduce(xor, (edges[a] for a in sub), frozenset())
            assert odd and reduce(xor, sub, 0) == reduce(xor, odd, 0)
    count["orders"] += 1
    count["charged"] += len(selected)


if __name__ == "__main__":
    # Graph names have three bits, followed by time positions. Use a
    # zero first time row and all-ones second and third rows.
    six = [(1, 0), (2, 0), (2, 16), (4, 16), (4, 48), (1, 48)]
    four = [(1, 0), (2, 0), (2, 16), (1, 16)]
    assert length(six) == 6 and length(four) == 4
    counts = Counter()
    for example in (six, four):
        for order in permutations(example):
            for offset in (None, 1, 16, 32, 48, 63):
                trace(order, offset, counts)
    print(dict(counts))
    assert min(counts.values()) > 0 and len(counts) == 4
