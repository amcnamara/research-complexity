"""Finite arithmetic tests for group dictionaries and conditional medians."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, log


def subsets(n):
    return [set(i for i, b in enumerate(bits) if b)
            for bits in product(range(2), repeat=n)]


def trees(p, q):
    """Test supporting planes and assignment covers on small boxes."""
    edges = list(product(range(p), range(p, p+q)))
    heights = {edge: 2**i for i, edge in enumerate(edges)}
    facets = []
    for t in combinations(edges, p+q-1):
        u = {0: 0}
        for _ in range(p+q):
            for a, j in t:
                if a in u:
                    u[j] = u[a]+heights[a, j]
                elif j in u:
                    u[a] = u[j]-heights[a, j]
        if len(u) != p+q:
            continue
        assert all((u[j] == u[a]+heights[a, j]) == ((a, j) in t) for a, j in edges)
        facets.append({(a, j): int(u[a]+heights[a, j] > u[j])
                       for a, j in edges if (a, j) not in t})
    assert len(facets) == p**(q-1)*q**(p-1)
    weights = {e: 1+i % 3 for i, e in enumerate(edges)}
    all_totals, covered = set(), set()
    for vals in product(*(range(w+1) for w in weights.values())):
        left = dict(zip(edges, vals))
        totals = [0]*(p+q)
        for (a, j), paid in left.items():
            totals[a] += paid
            totals[j] += weights[a, j]-paid
        all_totals.add(tuple(totals))
        if any(all(left[e] == bit*weights[e] for e, bit in f.items()) for f in facets):
            covered.add(tuple(totals))
    assert all_totals == covered
    return len(facets), len(covered)


def dictionaries():
    p, q, e = 3, 2, Q(1, 100)
    states = [None, *subsets(p)]
    edges = list(product(range(p), range(q)))
    reference = None
    tests = 0
    for w in product([Q(1, 2), Q(1), Q(3, 2)], repeat=p*q):
        X = dict(zip(edges, w))
        coefficients = defaultdict(list)
        for S in subsets(p):
            for T in subsets(q):
                g = []
                for a in range(p):
                    g.extend([int(a in S)*sum(X[a, j]-e for j in range(q) if j not in T),
                              int(a in S)*e*(q-len(T)),
                              int(a not in S)*sum(X[a, j] for j in T)])
                g.append(e*(p-len(S))*len(T))
                assert min(g) >= 0
                if len(T) == q-1:
                    coefficients[tuple(sorted(S))].append(g)
                for key in states:
                    star = key is None
                    chosen = set() if star else key
                    f = [v for a in range(p) for v in
                         (a not in chosen, not star and a not in chosen, a in chosen)]
                    f.append(star)
                    target = sum((X[a, j]-e if star else X[a, j]*(a not in chosen))
                                 for a, j in edges if a in S and j not in T)
                    target += sum((e if star else X[a, j]*(a in chosen))
                                  for a, j in edges if a not in S and j in T)
                    assert target == sum(x*y for x, y in zip(f, g))
                    tests += 1
        peaks = [[max(col) for col in zip(*vs)] for vs in coefficients.values()]
        # Include zero from the cuts at other selectors.
        order = [[tuple(sorted(set([0, *row]))).index(z) for z in row] for row in zip(*peaks)]
        if reference is None:
            reference = order
        assert reference == order
    return tests


def deficits():
    """Test the weighted rank choice in (11), including singleton cells."""
    L = 4
    count = 0
    for label in [lambda row: 0, lambda row: sum(row) % L,
                  lambda row: tuple(sorted(row)), lambda row: row]:
        cells = defaultdict(list)
        for row in product(range(L), repeat=4):
            cells[label(row)].append(row)
        for cell in cells.values():
            sums = []
            for j in range(4):
                groups = defaultdict(list)
                for row in cell:
                    groups[row[:j]].append(row[j])
                H, dev = 0, Q(0)
                for bucket in groups.values():
                    median = sorted(bucket)[len(bucket)//2]
                    dev += Q(sum(abs(z-median) for z in bucket), len(cell))
                    H += sum(log(len(bucket)/bucket.count(z)) for z in bucket)/len(cell)
                assert float(dev)+0.25+1e-12 >= exp(H-1)/2
                sums.append(log(L)-H)
            assert abs(sum(sums) - log(L**4/len(cell))) < 1e-12
            for column in [sums[:2], sums[2:]]:
                best = max((k/2)**3*exp(-2*d) for k, d in enumerate(sorted(column), 1))
                assert best+1e-12 >= exp(-3-sum(column))
            count += 1
    return count


if __name__ == "__main__":
    print("facets and integer totals", [trees(*sizes) for sizes in [(2, 2), (2, 3), (3, 3)]])
    print("dictionary equalities", dictionaries())
    print("level cells", deficits())
