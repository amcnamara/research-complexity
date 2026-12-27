"""Finite replay for the chain. Run with python3 replay.py (assertions on).

Positions and addresses in this file start at zero. Output i counts the
positions strictly to the left of the drop. Rows and columns are bit sets.
"""
from collections import Counter
from dataclasses import dataclass
from functools import cache
from itertools import product


def mask(values):
    return sum(1 << i for i, flag in enumerate(values) if flag)


@dataclass(frozen=True)
class Node:
    rows: int
    cols: int
    out: int | None
    children: tuple[int, ...]


def replay(n, m, pivot, overlap=False):
    assert n > 0 and m >= 2 and 0 <= pivot < n
    assert not overlap or m == 3
    rows = list(product(range(m), repeat=n))
    cols = range(1 << (m * n))
    X, Y = (1 << len(rows)) - 1, (1 << len(cols)) - 1
    address = {(i, x): mask(a[i] == x for a in rows)
               for i in range(n) for x in range(m)}
    bit = {(i, x): mask((b >> (m*i+x)) & 1 for b in cols)
           for i in range(n) for x in range(m)}
    dag = []

    def node(A, B, *children, out=None):
        assert bool(children) == (out is None)
        dag.append(Node(A, B, out, children))
        return len(dag) - 1

    @cache
    def scan(i, step=0, old=None):
        # The only surviving condition belongs to the preceding position.
        if step == 0:
            A, B = X, Y
        else:
            anchor = i-step, old
            A = address[anchor]
            B = bit[anchor] if step > 0 else Y ^ bit[anchor]
        if i < 0 or i >= n:
            return node(A, B, out=0 if i < 0 else n)

        @cache
        def branch(xs):
            a = A & sum(address[i, x] for x in xs)
            if len(xs) > 1:
                left, right = xs[:1], xs[1:]
                if overlap and step == 0 and len(xs) == 3:
                    left = xs[:2]  # two proper covers share the middle address
                return node(a, B, branch(left), branch(right))
            x, = xs
            zero = (node(a, B & ~bit[i, x], out=i) if step == 1
                    else scan(i-1, -1, x))
            one = (node(a, B & bit[i, x], out=i+1) if step == -1
                   else scan(i+1, 1, x))
            return node(a, B, zero, one)
        return branch(tuple(range(m)))

    root = scan(pivot)
    assert (dag[root].rows, dag[root].cols) == (X, Y)
    indegree, histories = Counter(), Counter({root: 1})
    patterns, tests, forced = {}, {}, {}
    overlaps = enlargements = 0
    for v in reversed(range(len(dag))):
        w = dag[v]
        assert w.rows and w.cols and histories[v]
        if w.children:
            a, b = w.children
            assert a < v and b < v
            left, right = dag[a], dag[b]
            for u in w.children:
                indegree[u] += 1
                histories[u] += histories[v]
                enlargements += bool(dag[u].rows & ~w.rows or dag[u].cols & ~w.cols)
                assert (w.rows & ~dag[u].rows or w.cols & ~dag[u].cols)
            overlaps += bool(w.rows & left.rows & right.rows and
                             w.cols & left.cols & right.cols)
            for r in range(len(rows)):
                if w.rows >> r & 1:
                    covered = 0  # union allows overlap
                    for u in w.children:
                        if dag[u].rows >> r & 1:
                            covered |= dag[u].cols
                    assert w.cols & ~covered == 0
            continue

        i = w.out
        scope = tuple(j for j in (i-1, i) if 0 <= j < n)
        projections = {tuple((j, a[j]) for j in scope) for r, a in enumerate(rows)
                       if w.rows >> r & 1}
        pat, = projections
        assert w.rows == mask(all(a[j] == x for j, x in pat) for a in rows)
        assert (i, pat) not in patterns
        patterns[i, pat] = v
        for j, x in pat:
            assert not w.cols & (bit[j, x] if j == i else ~bit[j, x])
        # All unique-fall test pairs with the other entries on its scope flipped.
        candidates = []
        for r, a in enumerate(rows):
            if not w.rows >> r & 1:
                continue
            B = Y
            for j in range(n):
                B &= bit[j, a[j]] if j < i else ~bit[j, a[j]]
            for j, x in pat:
                for y in range(m):
                    if y != x:
                        B &= ~bit[j, y] if j < i else bit[j, y]
            assert B and not B & ~w.cols
            candidates.append((1 << r, B))
        tests[v] = candidates

    # Directional statement. The first terminal may be either boundary.
    for v, pairs in tests.items():
        for u in tests:
            w = dag[u]
            if u != v and 0 < w.out < n:
                assert any(not a & w.rows and b & ~w.cols for a, b in pairs)

    # Propagate necessary labels up through single-incoming edges, then
    # check every local charge and its sum without counting path copies.
    for v, w in enumerate(dag):
        forced[v] = (not w.children or
                     any(forced[u] and indegree[u] == 1 for u in w.children))

    def inside(v):
        return v in tests and 0 < dag[v].out < n

    def weight(v):
        return -2 if inside(v) else 0 if forced[v] else 2

    def charge(v):
        return weight(v) if indegree[v] == 1 else 1 if inside(v) else 2

    for v, w in enumerate(dag):
        if w.children:
            assert sum(charge(u) for u in w.children) >= weight(v)
        if v != root:
            assert indegree[v] * charge(v) <= weight(v) + 4*(indegree[v]-1)

    # Nonempty intersections along *every* path. Count actual occurrences.
    seen = Counter()

    def unfold(v, A, B):
        w = dag[v]
        A, B = A & w.rows, B & w.cols
        assert A and B
        seen[v] += 1
        for u in w.children:
            unfold(u, A, B)

    unfold(root, X, Y)
    assert seen == histories
    N = (n-1)*m*m
    L = N + 2*m
    assert len(tests) == L
    excess = sum(d-1 for d in indegree.values())
    assert N <= 2*excess and len(dag) == 2*L - 1 + excess
    assert bool(overlaps) == overlap
    if not overlap:
        lengths = pivot, n-1-pivot
        leaves = m*sum(m**s + sum(m**j for j in range(1, s+1)) for s in lengths)
        assert max(seen.values()) == m**max(lengths)
        assert seen.total() == 2*leaves-1
        assert excess == (n-1)*m*(m-1)
        if m == 2:
            assert len(dag) == 10*n - 3
    return len(dag), len(tests), excess, max(seen.values()), seen.total(), overlaps, enlargements


if __name__ == "__main__":
    print("n m pivot(1-based) | nodes sinks excess maxCopies unrolled overlaps enlargements")
    for n, m in [(i, 2) for i in range(1, 6)] + [(2, 3), (3, 3)]:
        for k in range(n):
            print(n, m, k+1, "|", *replay(n, m, k))
    print(3, 3, 2, "|", *replay(3, 3, 1, overlap=True))
