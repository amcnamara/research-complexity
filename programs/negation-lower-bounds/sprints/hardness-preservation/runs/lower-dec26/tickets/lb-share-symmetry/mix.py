"""Exhaustive finite step of the six-module proof. Standard library only."""

from collections import Counter
from itertools import combinations, permutations, product

U = frozenset(range(6))
LARGE = frozenset(range(4))
PAIRS = tuple(map(frozenset, combinations(U, 2)))
TRIPLES = tuple(map(frozenset, combinations(U, 3)))
BRANCHES = (frozenset((0, 1, 4)), frozenset((2, 3, 5)))


def type_counts(pairs):
    # Unpinned count, then all six marked counts, separated by type.
    return tuple(sum(len(p & LARGE) == k and (i is None or i in p)
                     for p in pairs)
                 for k in range(3) for i in (None, *U))


def components(bottom, missing):
    # Top words are the complements of missing pairs.
    edges = {(i, j) for i in range(6) for j in range(6)
             if bottom[i].isdisjoint(missing[j])}
    allowed = set()
    for perm in permutations(range(6)):
        if all((i, j) in edges for i, j in enumerate(perm)):
            allowed.update(enumerate(perm))
    assert allowed  # every vertex is incident in each perfect matching
    parts = [{i} for i in range(12)]
    for i, j in sorted(allowed):
        a = next(s for s in parts if i in s)
        b = next(s for s in parts if 6 + j in s)
        if a != b:
            a.update(b)
            parts.remove(b)
    for part in parts:
        left = Counter(len(bottom[i] & LARGE) for i in part if i < 6)
        right = Counter(len(missing[i - 6] & LARGE) for i in part if i >= 6)
        assert left == right
        assert left.keys() == {1, 2} and left[1] == 2 * left[2]
    for triple in TRIPLES:
        if len(triple & LARGE) != 2:
            assert any(s <= triple for s in bottom)
            assert any(s.isdisjoint(triple) for s in missing)
    return len(parts)


def check():
    target = tuple(p for p in PAIRS if any(p <= b for b in BRANCHES))
    signature = type_counts(target)
    candidates = [L for L in combinations(PAIRS, len(target))
                  if type_counts(L) == signature]
    counts = Counter(components(L, J) for L, J in product(candidates, repeat=2))
    assert len(candidates) == 18
    assert counts == {1: 258, 2: 66}
    print(f"{len(candidates)} choices per endpoint, {sum(counts.values())} cases")
    print(f"components of the union of perfect matchings: {dict(sorted(counts.items()))}")


def degrees():
    # Direct alternating sum on every graph, including non-fixed orbits.
    for w in range(3, 8):
        k = (w + 1) // 2
        edges = {e: 1 << i for i, e in enumerate(combinations(range(w), 2))}
        cliques = [sum(edges[e] for e in combinations(t, 2))
                   for t in combinations(range(w), k)]
        coeff = 0
        for mask in range(1 << len(edges)):
            for clique in cliques:
                if (mask & clique) == clique:
                    coeff += (-1) ** (len(edges) - mask.bit_count())
                    break
        print(f"w={w} top coefficient={coeff}")
        if w in (3, 5, 7):
            assert coeff % w == 1
        elif w == 4:
            assert coeff % 2 == 1


if __name__ == "__main__":
    check()
    degrees()
