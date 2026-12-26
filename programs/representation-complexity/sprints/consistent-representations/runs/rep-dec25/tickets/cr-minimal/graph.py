"""Replay the graph criterion without importing a graph library. Python 3.12+."""
from itertools import combinations, product
from random import Random

SPINS = range(4)


def graph(n, edges):
    g = {(i, p): set() for i in range(n) for p in SPINS}
    for a, b in edges:
        assert a[0] != b[0]
        g[a].add(b)
        g[b].add(a)
    return g


def sparse(g, n, v, a):
    """Construct one assignment, immediately honoring each required pin."""
    remaining = set(range(n))
    pin, order = {}, []
    while remaining:
        if v not in remaining:
            v = min(remaining)
            a = 0
        pin[v] = a
        order.append(v)
        remaining.remove(v)
        p = next(i for i in SPINS if i != a and len(g[v, i]) <= 1)
        if g[v, p]:
            v, a = next(iter(g[v, p]))
    return pin, order


def residual(g, pin):
    return {i: {p: {j for j, t in g[i, p] if t != pin[j]}
                for p in SPINS if p != pin[i]} for i in pin}


def components(h, s):
    unused = set(s)
    while unused:
        frontier = {unused.pop()}
        part = set()
        while frontier:
            u = frontier.pop()
            part.add(u)
            visit = set().union(*h[u].values()) & unused
            frontier.update(visit)
            unused -= visit
        yield part


def ok(h, s, v):
    return all(any(not (c & nbrs) for nbrs in h[v].values())
               for c in components(h, s-{v}))


def greedy(h):
    s = set(h)
    while s:
        v = next((i for i in s if ok(h, s, i)), None)
        if v is None:
            return False
        s.remove(v)
    return True


def obstruction(h):
    for size in range(2, len(h)+1):
        for b in combinations(h, size):
            s = set(b)
            if (all(all(nbrs & s for nbrs in h[i].values()) for i in s)
                    and all(len(list(components(h, s-{i}))) == 1 for i in s)):
                return True
    return False


def check_pair():
    # A pin in the right block deletes one column. We need an untouched
    # surviving row on the left, or vice versa. Internal edges are completed.
    full = range(16)
    left = [15 << (4*i) for i in SPINS]
    right = [sum(1 << (4*i+j) for i in SPINS) for j in SPINS]
    bad = 0
    for mask in range(1 << len(full)):
        feasible = any(any(k != i and not mask & row & ~right[j]
                           for k, row in enumerate(left)) or
                       any(k != j and not mask & col & ~left[i]
                           for k, col in enumerate(right))
                       for i, j in product(SPINS, repeat=2))
        assert feasible == (min((mask & b).bit_count() for b in left+right) <= 1)
        bad += not feasible
    print("Two-block supports failing all transversal orders", bad)


def check():
    rng = Random(41)
    for n in range(2, 9):
        for j in range(80):
            bonds = list(combinations(range(n), 2))
            e = [((u, p), (v, q)) for u, v in bonds
                 for p, q in product(SPINS, repeat=2) if rng.random() < (j+1)/260]
            h = residual(graph(n, e), {u: rng.randrange(4) for u in range(n)})
            assert greedy(h) != obstruction(h)
            # Start with two unrestricted signs per block. Add a single edge
            # from each of the other signs to an unrestricted one.
            e = [(a, b) for a, b in e if min(a[1], b[1]) >= 2]
            for i, p in product(range(n), range(2)):
                v = (i+rng.randrange(1, n)) % n
                e.append(((i, p), (v, rng.randrange(2, 4))))
            g = graph(n, e)
            x, y = rng.randrange(n), rng.randrange(4)
            pin, order = sparse(g, n, x, y)
            assert pin[x] == y and set(order) == set(range(n))
            h = residual(g, pin)
            for k, v in enumerate(order):
                assert ok(h, set(order[k:]), v)
                assert any(not (nbrs & set(order[k+1:])) for nbrs in h[v].values())
    print("560 random transversal checks and 560 sparse constructions")


if __name__ == "__main__":
    check_pair()
    check()
