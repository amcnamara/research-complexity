"""Build and verify the shared-state construction on small full products.

Each bit set represents one whole side of a rectangle. Unused states
are removed only for reporting reachable size. Edges point to earlier
nodes. A bit in an input word gives the private bit on that edge.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations


def replay(name, edges, shape, charge):
    n = 1+max(max(e) for e in edges)
    size = 1 << len(edges)
    full = (1 << size)-1
    nodes = []
    bound = 0

    def rows(test):
        return sum(1 << a for a in range(size) if test(a))

    def cross(X, Y):
        return sum(1 << i for i, (u, v) in enumerate(edges)
                   if (u in X and v in Y) or (v in X and u in Y))

    def make(A, B, label):
        nodes.append((A, B, label))
        return len(nodes)-1

    @lru_cache(None)
    def odd(chi, u):
        return rows(lambda b: ((b & u).bit_count()+chi) % 2 == 1)

    def part(t):
        nonlocal bound
        leaf = isinstance(t, int)
        if leaf:
            Z = {t}
            fresh = 0
        else:
            X, bx, left = part(t[0])
            Y, by, right = part(t[1])
            assert not X & Y
            Z = X | Y
            fresh = cross(X, Y)
        boundary = cross(Z, set(range(n))-Z)
        assert not fresh & boundary
        bound = max(bound, (boundary | fresh).bit_count())
        chi = len(Z & charge) % 2
        states = {}

        def branch(A, B, given, rem):
            if rem:
                bit = rem & -rem
                hi = A & rows(lambda a: a & bit)
                p = branch(A ^ hi, B, given, rem ^ bit)
                q = branch(hi, B, given | bit, rem ^ bit)
                return make(A, B, (p, q))
            # Whole child states take over, forgetting the rest of the cut.
            return make(A, B, (left[given & bx], right[given & by]))

        u = boundary
        while True:
            A = rows(lambda a: a & boundary == u)
            B = odd(chi, u)
            states[u] = make(A, B, t) if leaf else branch(A, B, u, fresh)
            if not u:
                break
            u = (u-1) & boundary
        return Z, boundary, states

    V, empty, table = part(shape)
    assert V == set(range(n)) and empty == 0 and len(table) == 1
    assert nodes[table[0]][:2] == (full, full)
    assert len(nodes) <= (3*n-2) * (1 << bound)
    reachable = set()
    parents = Counter()
    enlarged = 0
    overlap = 0

    def verify(i):
        nonlocal enlarged, overlap
        if i in reachable:
            return
        reachable.add(i)
        A, B, action = nodes[i]
        if isinstance(action, int):
            mask = cross({action}, V-{action})
            for a in range(size):
                if A >> a & 1:
                    assert not B & ~odd(int(action in charge), a & mask)
            return
        x, y = action
        assert x < i and y < i
        X, U, _ = nodes[x]
        Y, W, _ = nodes[y]
        for a in range(size):
            if A >> a & 1:
                cols = (U if X >> a & 1 else 0) | (W if Y >> a & 1 else 0)
                assert not B & ~cols
        for j, R, S in ((x, X, U), (y, Y, W)):
            if A & R and B & S:
                parents[j] += 1
                enlarged += int(bool(R & ~A or S & ~B))
                verify(j)
        overlap += int(bool(A & X & Y and B & U & W))

    verify(table[0])
    print(name, "pairs", size*size, "budget", bound, "allocated", len(nodes),
          "reachable", len(reachable), "shared", sum(k > 1 for k in parents.values()),
          "enlarged", enlarged, "overlap", overlap)


if __name__ == "__main__":
    replay("path", [(i, i+1) for i in range(5)], (((0, 1), 2), (3, (4, 5))), {0})
    replay("subdivided star", [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)],
           (((0, 1), 2), (3, (4, 5))), {4})
    replay("K4", list(combinations(range(4), 2)), ((0, 1), (2, 3)), {2})
    replay("K3,3", [(i, j) for i in range(3) for j in range(3, 6)],
           (((0, 3), 1), (4, (2, 5))), {0})
