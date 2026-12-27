"""Finite incidence and report checks for the fixed-fraction bound."""
from itertools import combinations, permutations, product


def subsets(seq):
    return [tuple(s) for k in range(len(seq) + 1) for s in combinations(seq, k)]


def length(columns, points):
    # Any order counts at most one new question per supplier.
    # The suppliers in a triangular list can start such an order.
    best = 0
    for order in permutations(points):
        seen = set()
        size = 0
        for x in order:
            hits = {z for z in columns if x in z}
            size += bool(hits - seen)
            seen |= hits
        best = max(best, size)
    return best


def all_three():
    X = (0, 1, 2)
    columns = tuple(frozenset(s) for s in subsets(X) if s)
    families = subsets(columns)
    rank = {A: length(A, X) for A in families}
    row_cases = vertices = patterns = 0
    for A in families:
        a = rank[A]
        for B in families:
            rows = {tuple(z.isdisjoint(w) for w in B) for z in A}
            assert len(rows) <= sum(a**i for i in range(rank[B] + 1))
            row_cases += 1
        neighbors = {z: tuple(w for w in A if z.isdisjoint(w)) for z in A}
        for N in neighbors.values():
            U = tuple(w for w in A if any(w in neighbors[z] for z in N))
            types = {neighbors[z] for z in N}
            assert len(types) <= sum(rank[N]**i for i in range(rank[U] + 1))
            vertices += 1
        for x in X:
            missed = tuple(z for z in A if x not in z)
            union = frozenset()
            used = 0
            for z in missed:
                if z - union:
                    used += 1
                    union |= z
            assert used <= a
            assert tuple(z for z in A if z <= union) == missed
            patterns += 1
    print("row families, neighborhoods, miss encodings", row_cases, vertices, patterns)


def supports(n):
    points = frozenset(permutations(range(n), 2))
    questions = [(i, S) for i in range(n)
                 for S in combinations([j for j in range(n) if j != i], 2)]
    sets = {(i, S): frozenset((a, b) for a, b in points
                              if b == i or (a == i and b not in S))
            for i, S in questions}
    return points, sets


def reciprocal():
    tested = edges = 0
    for n in range(5, 11):
        points, sets = supports(n)
        for z, w in combinations(sets, 2):
            i, S = z
            j, T = w
            assert sets[z].isdisjoint(sets[w]) == (i in T and j in S)
            tested += 1
            if i in T and j in S:
                # On every legal question the bit for the first endpoint
                # or the second is determined by the named supplier.
                for x in sets[z] | sets[w]:
                    bit = int(x in sets[w])
                    assert bit == (0 if x in sets[z] else 1)
                    edges += 1
        for (i, (a, b)), A in sets.items():
            for center in (a, b):
                candidates = [S for (j, S), B in sets.items()
                              if j == center and A.isdisjoint(B)]
                assert len(candidates) == n - 2
                common_pool = {x for x in points if center in x} - {(center, i)}
                assert all(len(common_pool - sets[center, S]) == 1 for S in candidates)
    print("reciprocal adjacency tests, legal endpoint tests", tested, edges)


def second_test():
    # Add a supplier incident to just one partner. This preserves the graph
    # and can increase any neighborhood length by at most one.
    n = 17
    points, sets = supports(n)
    v = (0, (1, 2))
    labels = [k for k in range(n) if k != 1]
    partners = [(1, (0, k if k != 0 else 2)) for k in labels]
    ends = [(k, (1, 2) if k == 0 else (0, 1)) for k in labels]
    added = (-1, -1)
    sets[1, (0, 3)] |= {added}
    points |= {added}
    M, d = len(labels), 6
    assert len(set(partners)) < M
    for j, k in enumerate(labels):
        assert sets[v].isdisjoint(sets[partners[j]])
        assert sets[partners[j]].isdisjoint(sets[ends[j]])
        assert [i for i, w in enumerate(ends) if (1, k) in sets[w]] == [j]
    pattern = {x: tuple(j for j, z in enumerate(partners) if x in sets[z])
               for x in points}
    small = [x for x in points if 2*d*len(pattern[x]) < M]
    active = {j for x in small for j in pattern[x]}
    assert 0 < 2 * len(active) < M
    for x in points - set(small):
        assert all(x not in sets[ends[j]] for j in pattern[x])
    assert len(set(pattern.values())) <= (M + 1)**d
    print("two-step length witnessed, distinct partners, patterns, light union",
          M, len(set(partners)), len(set(pattern.values())), len(active))


def ball_rule(A):
    # Indices in A are questions. The supports in A may repeat.
    V = tuple(range(len(A)))
    N = {v: frozenset(w for w in V if A[v].isdisjoint(A[w])) for v in V}
    twin = {N[v]: v for v in V}
    reps = tuple(twin.values())
    representative = {v: twin[N[v]] for v in V}
    balls = {v: {v} | {u for u in reps if u in N[v] or N[v] & N[u]}
             for v in reps}
    color, first = {}, {}
    for v in reps:
        forbidden = {color[w] for w in color if balls[v] & balls[w]}
        color[v] = next(i for i in range(len(reps)) if i not in forbidden)
        first[v] = {w: min(A[w]) for w in balls[v]}
    count = 0
    for labels in product((-1, 0, 1), repeat=len(A)):
        zero = {v for v in V if labels[v] == 0}
        one = {v for v in V if labels[v] == 1}
        if not zero or not one or any(not one <= N[v] for v in zero):
            continue
        for z in zero | one:
            v = representative[z]
            code = color[v]
            data = {}
            for w in zero | one:
                block = first[v][representative[w]]
                assert data.setdefault(block, labels[w]) == labels[w]
            for w in zero | one:
                reader_vertex = representative[w]
                candidates = [u for u in balls[reader_vertex] if color[u] == code]
                assert len(candidates) == 1
                center = candidates[0]
                assert data[first[center][reader_vertex]] == labels[w]
                count += 1
    return count


def ball_tests():
    total = 0
    supports3 = [frozenset(s) for s in subsets(range(3)) if s]
    for A in subsets(supports3):
        total += ball_rule(A)
    # Repeated copies with identical open neighborhoods.
    total += ball_rule(supports3 + supports3[:2])
    # In a ten-cycle, distinct centers at distance five reuse a color.
    independent = [s for s in subsets(range(10))
                   if all((v + 1) % 10 not in s for v in s)]
    total += ball_rule([frozenset(i for i, s in enumerate(independent) if v in s)
                        for v in range(10)])
    print("radius-two forced answers", total)


def prices():
    # eta=1/r. Use exponent comparisons with integers only.
    # d is a multiple of r, M is a multiple of 2*d*r.
    for r in range(3, 67):
        ell = (4*r - 1).bit_length()
        d = r * ell
        assert (1 << (d // r)) >= 4*r
        unit = 2*d*r
        M = unit * 32*d*ell
        assert (M + 1)**d * (4*r) <= (1 << (M // unit))
        # Convexity estimate in the proof, raised to the r-th power.
        assert (2*r)**r <= 2 * (2*r - 1)**r
    print("integer potential checks", 64)


def palette():
    # In each clique a class specifies one of two bins. Colors are reused
    # across bins and cliques. Test every legal query within a clique.
    total = 0
    for h in range(2, 9):
        width = (h + 1) // 2
        library = [(0,)*width, (1,)*width]
        library += [tuple(((i >> j) & 1) ^ flip for i in range(width))
                    for j in range((width - 1).bit_length()) for flip in (0, 1)]
        for bin_id in (0, 1):
            for a, b in permutations(range(h), 2):
                required = {v % width: int(v == b) for v in (a, b)
                            if v // width == bin_id}
                index = next(i for i, table in enumerate(library)
                             if all(table[j] == bit for j, bit in required.items()))
                for v in (a, b):
                    if v // width == bin_id:
                        assert library[index][v % width] == int(v == b)
                        total += 1
    print("bit-library answers", total)


if __name__ == "__main__":
    all_three()
    reciprocal()
    second_test()
    ball_tests()
    prices()
    palette()
