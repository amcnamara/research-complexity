"""Finite integer checks of the repeated stage argument. No LP or group search."""
from itertools import combinations, product
from math import gcd


def edge(u, v):
    assert u != v
    return (min(u, v), max(u, v))


def packets(L, d):
    return [tuple(tuple(range(k, k+d)) for k in range(j, j+4*d, d))
            for j in range(0, 4*d*L, 4*d)]


def stage(P, i):
    cliques, retired = [], []
    for j, (A, B, C, D) in enumerate(P):
        if j <= i:
            cliques.append(A+B)
            retired.extend(C+D)
        else:
            cliques.extend([A+C, B+D])
    return cliques, set(retired)


def mixed(P, i, a, b, c, d, edges):
    K, R = stage(P, i)
    first = next(g for g in K if a in g)
    second = next(g for g in K if g != first)
    # Start with a,c together and move b,d out together.
    swap = {b: second[0], d: second[1], second[0]: b, second[1]: d}
    initial = {swap.get(v, v): h for h, g in enumerate(K) for v in g}
    assert initial[a] == initial[c] != initial[b] == initial[d]
    assert set(initial) == set().union(*K)
    tests = []
    for left, right in product((False, True), repeat=2):
        p = {}
        if left:
            p.update({a: b, b: a})
        if right:
            p.update({c: d, d: c})
        colors = {p.get(x, x): k for x, k in initial.items()}
        tests.append(((-1)**(left + right), colors))
    def status(colors, x):
        return 0 if x in colors else 1 if x in R else 2
    target = {edge(a, c): 2, edge(b, d): 2, edge(a, d): -2, edge(b, c): -2}
    for x, y in edges:
        # Track both orientations and all pair categories, including inactive labels.
        for u, v in [(x, y), (y, x)]:
            coeff = {}
            for sign, colors in tests:
                same = u in colors and colors[u] == colors.get(v)
                key = (status(colors, u), status(colors, v), same)
                coeff[key] = coeff.get(key, 0) + sign
            val = target.get((x, y), 0)
            assert coeff.get((0, 0, True), 0) == val
            assert coeff.get((0, 0, False), 0) == -val
            assert all(not value or key[:2] == (0, 0)
                       for key, value in coeff.items())
    return {key: x//2 for key, x in target.items()}


def rank(rows):
    base = {}
    for row in rows:
        while any(row):
            j = next(i for i, v in enumerate(row) if v)
            if j not in base:
                base[j] = row
                break
            y = base[j]
            row = [y[j]*a - row[j]*b for a, b in zip(row, y)]
            g = gcd(*row)
            if g:
                row = [v//g for v in row]
    return len(base)


def check(L, d):
    P = packets(L, d)
    n = 4*d*L
    edges = list(combinations(range(n+1), 2))  # root n
    old = set()
    high = []
    contrasts = []
    for i, (A, B, _, _) in enumerate(P):
        cliques, R = stage(P, i)
        assert len(cliques) == 2*L-i-1
        within = {edge(x, y) for K in cliques for x, y in combinations(K, 2)}
        high.append((cliques, within))
        prefix = within | {(x, y) for x, y in edges if x in R or y in R}
        assert old <= prefix
        assert {edge(a, b) for a in A for b in B} <= prefix - old
        old = prefix
        for a, c in product(A[1:], B[1:]):
            contrasts.append(mixed(P, i, a, A[0], c, B[0], edges))
    gram = [[sum(u*v.get(z, 0) for z, u in row.items())
             for v in contrasts] for row in contrasts]
    assert rank(gram) == L*(d-1)**2
    # All combinations for small cases, then vary one coordinate at a time.
    choices = [list(product(A, B)) for A, B, _, _ in P]
    trials = product(*choices) if d**(2*L) <= 5000 else (
        [C[0] if k != j else p for k, C in enumerate(choices)]
        for j in range(L) for p in choices[j])
    count = 0
    for joins in trials:
        tree, bits = set(), set()
        for (a, b), (A, B, C, D) in zip(joins, P):
            tree.update(edge(A[0], x) for x in A[1:]+C)
            tree.update(edge(B[0], x) for x in B[1:]+D)
            tree.update((edge(a, b), edge(A[0], n)))
            bits.update((a, b, C[0], D[0]))
        assert len(tree) == n
        seen = {n}
        while len(seen) <= n:
            now = seen | {z for x, y in tree if x in seen or y in seen for z in (x, y)}
            assert seen < now
            seen = now
        for cliques, within in high:
            assert len(tree & within) == len(cliques)*(2*d-1)
            assert all(len(bits.intersection(K)) == 2 for K in cliques)
        count += 1
    print("groups", L, "half-size", d, "contrast rank", len(contrasts),
          "tree and word pairs", count)


def profiles(L):
    count = 0
    for apart in product((0, 1), repeat=L):
        for same in product((0, 1), repeat=L):
            for i in range(L):
                used = any(apart[:i])
                discarded = apart[i] and not used
                live = not used and not any(same[i:])
                if live and not discarded:
                    assert apart[i] == same[i] == 0
                count += 1
    print("position and slot profiles", count)


if __name__ == "__main__":
    for dims in [(2, 2), (3, 3), (4, 2), (3, 5)]:
        check(*dims)
    profiles(7)
