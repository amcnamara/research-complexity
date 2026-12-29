"""Local replay on 4-regular rings. No asymptotic or split-family inference."""
from functools import cache
from itertools import combinations, product

ALL = frozenset(range(16))
ZERO = frozenset([0])
ONE = frozenset([1])  # distinguished outgoing successor edge


def dim(points):
    if not points:
        return 0
    origin = next(iter(points))
    pivots = {}
    for x in points:
        x ^= origin
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def replay(g):
    # Groups of g consecutive vertices. The first 8 groups carry the low
    # pairs, and the next 8 carry the high pairs, one endpoint per group.
    n = 16*g
    neigh = [[(v+j) % n for j in (1, -1, 2, -2)] for v in range(n)]
    ext = [[i for i, u in enumerate(neigh[v]) if u//g != v//g]
           for v in range(n)]
    D = sum(map(len, ext))
    low = [g*(2*i+1)-1 for i in range(4)]
    high = [g*(2*i+9)-1 for i in range(4)]
    blocks = [range(i, i+g) for i in range(0, n, g)]
    # Disjoint class counts, plus a capped, nonuniform additive coordinate.
    labels = [[(v % g + 3*t) % 5 for t in range(16)] for v in range(n)]

    @cache
    def local(i, words):
        group = blocks[i]
        inside = [(v, j, u, neigh[u].index(v)) for v in group
                  for j, u in enumerate(neigh[v]) if v < u and u in group]
        outside = [(v, j) for v in group for j in ext[v]]
        points = set()
        for a in product(*words):
            if all(((a[v % g] >> j) ^ (a[u % g] >> k)) & 1 == 0
                   for v, j, u, k in inside):
                points.add(sum(((a[v % g] >> j) & 1) << b
                               for b, (v, j) in enumerate(outside)))
        assert points
        hist = [0]*5
        for v, word in zip(group, words):
            for t in word:
                hist[labels[v][t]] += 1
        return (dim(points), *hist)

    def record(W):
        r, *obs = map(sum, zip(*(local(i, tuple(W[v] for v in group))
                                 for i, group in enumerate(blocks))))
        return (r, *obs, min(133, sum(j*c for j, c in enumerate(obs))))

    @cache
    def column(a):
        # Constant table bits on the path 0 to a+1, then toggle address 1
        # on {a,a+1}. Compute all satisfying local tuples from these tables.
        def value(u, v, z):
            e = tuple(sorted((u, v)))
            return int(e[1] == e[0]+1 and e[0] <= a) ^ (z & (e == (a, a+1)))
        return [frozenset(t for t in ALL
                          if sum(value(v, u, (t >> j) & 1)
                                 for j, u in enumerate(neigh[v])) % 2 == (v == 0))
                for v in range(n)]

    patterns = [(set(x), set(y)) for k in (1, 2, 3)
                for x in combinations(range(4), k)
                for y in combinations(range(4), k) if x != y]
    states = paths = 0
    for (I, J), (X, Y) in zip(patterns, reversed(patterns)):
        a, b = high[min(X-Y)], high[min(Y-X)]
        c = low[min(I-J)]
        assignment = [0]*n
        for u in [a] + [low[i] for i in I]:
            assignment[u], assignment[u+1] = 1, 2
        W = [frozenset([t]) for t in assignment]
        seen = []
        last = [frozenset()]*n

        def check(early):
            nonlocal states
            states += 1
            assert all(last[v] <= W[v] and assignment[v] in W[v] for v in range(n))
            last[:] = W
            N = W.copy()
            if early:
                for i, v in enumerate(low):
                    N[v] = ONE if i in J else ZERO
            else:
                for i, v in enumerate(high):
                    N[v] = (N[v] - ONE) | (ONE if i in Y else frozenset())
            assert all(s <= t for s, t in zip(N, column(c if early else a)))
            z = record(W)
            assert z == record(N)
            if seen:
                assert all(i <= j for i, j in zip(seen[-1], z))
                assert z[0] - seen[-1][0] <= 1
            seen.append(z)

        def release(v, goal, early):
            assert W[v] <= goal
            for t in sorted(goal - W[v]):
                W[v] = W[v] | frozenset([t])
                check(early)

        check(True)
        # Release internal bits at ordinary vertices before growing boundary
        # patterns. One distinguished vertex per group keeps this a product.
        frozen = low + [v+1 for v in low]
        changes = set(frozen + high + [a+1])
        for v in range(n):
            if v not in changes:
                release(v, frozenset(t for t in ALL if all(
                    (t ^ assignment[v]) & (1 << j) == 0 for j in ext[v])), True)
        for v in sorted(range(n), key=changes.__contains__):
            if v in frozen:
                continue
            goal = ALL
            if v in high:
                goal = frozenset(range(0, 16, 2)) if v in (a, b) else ALL - ONE
                if high.index(v) in X:
                    goal |= ONE
            if v == a+1:
                goal = frozenset(t for t in ALL if t & 2)
            release(v, goal, True)
        # The positive is unchanged here. The negative and its table change.
        check(False)
        for v in frozen:
            release(v, ALL, False)
        assert set(z[0] for z in seen) == set(range(D-1))
        assert set(z[0]//7 for z in seen) == set(range(1+(D-2)//7))
        paths += 1
    print(f"group size {g}, D={D}, paths={paths}, paired states={states}")


if __name__ == '__main__':
    for size in (1, 2, 3):
        replay(size)
