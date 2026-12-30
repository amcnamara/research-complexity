"""Finite checks for the permutation complement and the allowed leaf price."""
from itertools import combinations, permutations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def plus(p, q):
    return tuple(a+b for a, b in zip(p, q))


def difference(p, q):
    return tuple(a-b for a, b in zip(p, q))


def exposed(points, w):
    values = {p: dot(p, w) for p in points}
    h = max(values.values())
    return h, {p for p in values if values[p] == h}


def trees(n, edges):
    # Check cut incidence directly, with one side distinguished by vertex 0.
    cuts = [{i for i, (a, b) in enumerate(edges) if (a in S) != (b in S)}
            for k in range(1, n) for S in combinations(range(1, n), k)]
    return {tuple(int(i in T) for i in range(len(edges)))
            for T in combinations(range(len(edges)), n-1)
            if all(C.intersection(T) for C in cuts)}


def weak_orders(m):
    for levels in range(1, m + 1):
        for w in product(range(levels), repeat=m):
            if len(set(w)) == levels:
                yield w


def check_four():
    edges = list(combinations(range(4), 2))
    P = trees(4, edges)
    m = len(edges)
    assert len(P) == 16 and m == 6
    R = list(permutations(range(1, m + 1)))
    # Doubled x and p. For each x check the greatest possible y(E) on the
    # finite sample, including every midpoint of two (possibly equal) trees.
    midpoints = {plus(a, b) for a in P for b in P}
    tests = []
    for x in product(range(3), repeat=m):
        if sum(x) % 2 or sum(x) in (0, 2*m):
            continue
        k = sum(x) // 2
        cap = max(sum(min(a, b) for a, b in zip(x, p)) for p in midpoints)
        tests.append((x, k*(2*m-k+1) - cap))
    Q = set()
    split = {}
    for r in R:
        _, vertices = exposed(P, r)
        assert len(vertices) == 1
        b, = vertices
        q = difference(r, b)
        Q.add(q)
        split[r] = b, q
        for k in range(1, m+1):
            mask = tuple(int(j > m-k) for j in r)
            assert dot(b, mask) == max(dot(p, mask) for p in P)
        assert all(dot(x, q) <= cap for x, cap in tests)
    for p, q in product(P, Q):
        v = sorted(plus(p, q), reverse=True)
        assert sum(v) == m*(m+1)//2
        assert all(2*sum(v[:k]) <= k*(2*m-k+1) for k in range(1, m))
    orders = tied = pairs = 0
    for w in weak_orders(m):
        hR, FR = exposed(R, w)
        hP, FP = exposed(P, w)
        hQ, FQ = exposed(Q, w)
        assert hR == hP + hQ
        assert {split[r][0] for r in FR} == FP
        assert {split[r][1] for r in FR} == FQ
        for p, q in product(FP, FQ):
            # Membership in R is already checked, even for nonvertices.
            assert dot(plus(p, q), w) == hR
            pairs += 1
        orders += 1
        tied += len(FR) > 1
    assert orders == 4683 and tied == orders - len(R)
    print("K4 permutations, complementary readings, tree sums",
          len(R), len(Q), len(P)*len(Q))
    print("half-grid x, tree midpoints, permutation tests",
          len(tests), len(midpoints), len(R)*len(tests))
    print("orders, tied orders, maximizing pairs", orders, tied, pairs)

    # All subtour prices on K4, then the three-edge core with vertex 3 omitted.
    rows = 0
    for s in (2, 3):
        for S in combinations(range(4), s):
            w = tuple(int(i in S and j in S) for i, j in edges)
            A = [4*sum(w[i] for i, e in enumerate(edges) if a in e) - sum(w)
                 for a in range(4)]
            assert all(A[i] != 0 and (A[i] > 0) == (i in S) for i in range(4))
            assert exposed(P, w)[0] == s - 1
            rows += 1
    core = [i for i, e in enumerate(edges) if 3 not in e]
    w = tuple(int(i in core) for i in range(m))

    def projected(points):
        return {tuple(v[i] for i in core) for v in exposed(points, w)[1]}

    assert projected(P) == set(permutations((1, 1, 0)))
    assert projected(Q) == set(permutations((5, 4, 4)))
    assert projected(R) == set(permutations((6, 5, 4)))
    assert (2, 1, -1) in {difference(r, q) for r in projected(R) for q in projected(Q)}
    print("subtours, projected sizes", rows, *(len(projected(A)) for A in (P, Q, R)))


def check_six():
    edges = list(combinations(range(6), 2))
    P = trees(6, edges)
    assert len(P) == 1296
    core = tuple(int(j < 3) for i, j in edges)
    u = tuple(0 if j < 3 else (1 if j == i + 3 else -1) for i, j in edges)
    required = {i for i, a in enumerate(u) if a == 1}
    expected = {p for p in P if dot(p, core) == 2 and all(p[i] for i in required)}
    assert len(expected) == 3
    assert exposed(P, u)[1] == expected
    for scale in (13, 101, 1009):
        # The tested price is core + u / scale, cleared of denominators.
        assert sum(map(abs, u)) < scale
        assert exposed(P, tuple(scale*a+b for a, b in zip(core, u)))[1] == expected
    print("K6 trees, primary winners, three-leaf winners",
          len(P), len(exposed(P, core)[1]), len(expected))


if __name__ == "__main__":
    check_four()
    check_six()
