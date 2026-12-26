"""Finite checks of Hall pruning, the counting gate and product rectangles."""
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter


def verify(s, width):
    # Child words have width two or three.
    # The positional ordering of a tuple is immaterial for a full permutation.
    alphabet = range(1 << width)
    words = list(combinations_with_replacement(alphabet, s))
    perms = list(permutations(range(s)))
    counts = Counter()
    for a, b in product(words, repeat=2):
        A, B = [[x.bit_count() for x in w] for w in (a, b)]
        d = sum(B)-sum(A)
        if d < 0:
            continue
        edges = [[x & ~y == 0 for y in b] for x in a]
        relaxed = [[edges[i][j] or B[j]-A[i] > d for j in range(s)] for i in range(s)]
        counts["examples"] += 1
        counts["relaxed"] += edges != relaxed
        matches = 0
        for p in perms:
            h = all(edges[i][j] for i, j in enumerate(p))
            assert h == all(relaxed[i][j] for i, j in enumerate(p))
            matches += h
        if matches:
            counts["multiple"] += matches > 1
            continue
        counts["unmatched"] += 1
        before = counts["deficient"]
        for mask in range(1, 1 << s):
            U = [i for i in range(s) if mask >> i & 1]
            V = {j for i in U for j, e in enumerate(relaxed[i]) if e}
            if len(U) <= len(V):
                continue
            # The OR over desired rows of ANDs against every outside
            # column is 1 on those rows and 0 off the neighbour set.
            # Direct containment of the row word is a valid child test.
            def hit(x):
                return any(all(a[i] & ~x == 0 for j in range(s) if j not in V)
                           for i in U)
            gates = [hit(x) for x in alphabet]
            assert all(gates[a[i]] for i in U)
            assert all(not gates[b[j]] for j in range(s) if j not in V)
            assert sum(gates[x] for x in a) >= len(U) > sum(gates[x] for x in b)
            counts["deficient"] += 1
        assert counts["deficient"] > before
    return counts


def rectangles(n, k):
    # A disjoint-coordinate product would give two different ways of
    # writing the same sum of two clique incidence vectors.
    edges = list(combinations(range(n), 2))
    cliques = [sum(1 << (2*i) for i, (x, y) in enumerate(edges) if x in s and y in s)
               for s in combinations(range(n), k)]
    sums = set()
    for a, b in combinations_with_replacement(cliques, 2):
        assert a+b not in sums
        sums.add(a+b)
    return len(sums)


def swaps():
    cases = 0
    for n in range(2, 10):
        for v in combinations_with_replacement(range(5), n):
            if max(Counter(v).values()) >= n-1 or n < 4:
                continue
            unequal = [{i, j} for i, j in combinations(range(n), 2) if v[i] != v[j]]
            assert any(not a & b for a, b in combinations(unequal, 2))
            cases += 1
    return cases


if __name__ == "__main__":
    print("child tables:", sum((verify(s, w) for w in (2, 3)
                                for s in range(1, 6 if w == 2 else 4)), Counter()))
    print("clique sums:", sum(rectangles(n, k) for n in range(3, 11) for k in range(2, n)))
    print("disjoint swap cases:", swaps())
