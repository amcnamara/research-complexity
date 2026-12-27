"""Independent checks of two-name component composition at degree at most two.

There is no call to the parent's word automaton or its shortest-word routine.
A signature here is for an empty assignment with an optional marked vertex.
"""
from functools import lru_cache


def components(cap, limit):
    for n in range(1, limit+1):
        if min(n-1, 2) <= cap:
            yield (n, False)
        if cap == 2 and n >= 3:
            yield (n, True)


def assemble(parts):
    adj = []
    for n, cycle in parts:
        base = len(adj)
        adj.extend(set() for _ in range(n))
        for j in range(n-1+cycle):
            a, b = base+j, base+(j+1) % n
            adj[a].add(b)
            adj[b].add(a)
    return adj


class Signatures:
    def __init__(self, q):
        self.levels = [{} for _ in range(q)]

    def of(self, g, first=None):
        # The last index stands for a variable not yet assigned.
        none = len(g)
        domain = range(none+1)
        table = [[int(x == none) + 2*(y == none) + 4*(x == first)
                  + 8*(y == first) + 16*(x == y and x < none)
                  + 32*(x < none and y in g[x]) for y in domain] for x in domain]
        for labels in self.levels:
            # Rebind either name, always to an actual vertex.
            rows = [frozenset(row[:-1]) for row in table]
            cols = list(map(frozenset, zip(*table[:-1])))
            table = [[labels.setdefault((prev, row, col), len(labels))
                      for prev, col in zip(line, cols)] for line, row in zip(table, rows)]
        return table[none][none]


def multisets(options, limit, start=0):
    yield ()
    for i in range(start, len(options)):
        if options[i][0] > limit:
            break
        for tail in multisets(options, limit-options[i][0], i):
            yield (options[i],)+tail


def control(cap, q, limit):
    types = Signatures(q)
    options = list(components(cap, limit))
    indices, reps, slot = {}, [], {}
    for a in options:
        code = types.of(assemble([a]))
        slot[a] = indices.setdefault(code, len(indices))
        if slot[a] == len(reps):
            reps.append(a)

    def add(vec, i):
        return vec[:i]+(min(q+1, vec[i]+1),)+vec[i+1:]

    zero = (0,)*len(reps)
    feasible = [set() for _ in range(limit+1)]
    feasible[0].add(zero)
    for n in range(limit):
        for old in feasible[n]:
            for a in options:
                if n+a[0] <= limit:
                    feasible[n+a[0]].add(add(old, slot[a]))

    @lru_cache(None)
    def contribution(a, final):
        # Remove the component containing the marker *after* clipping.
        rest = list(final)
        rest[slot[a]] -= 1
        assert min(rest) >= 0
        g = assemble([a]+[r for r, count in zip(reps, rest) for _ in range(min(q, count))])
        return tuple(types.of(g, i) for i in range(a[0]))

    # Direct enumeration on one representative of each isomorphism class.
    direct = [set() for _ in range(limit+1)]
    graphs = positions = 0
    for parts in multisets(options, limit):
        if not parts:
            continue
        g = assemble(parts)
        final = zero
        for a in parts:
            final = add(final, slot[a])
        actual = tuple(types.of(g, i) for i in range(len(g)))
        forecast = tuple(x for a in parts for x in contribution(a, final))
        assert actual == forecast, (cap, q, parts)
        direct[len(g)].add(tuple(sorted(actual)))
        graphs += 1
        positions += len(g)

    # The bounded algorithm needs only one signed total. Here we keep
    # whole sorted multisets of rooted types for a stronger comparison.
    via = [set() for _ in range(limit+1)]
    contexts = set().union(*feasible[1:])
    for final in contexts:
        current = [set() for _ in range(limit+1)]
        current[0].add((zero, ()))
        for n in range(limit+1):
            for vec, profile in current[n]:
                if vec == final:
                    via[n].add(profile)
                for a in options:
                    if n+a[0] > limit:
                        break
                    idx = slot[a]
                    new = add(vec, idx)
                    if new[idx] <= final[idx]:
                        nxt = tuple(sorted(profile+contribution(a, final)))
                        current[n+a[0]].add((new, nxt))
    assert direct == via and not via[0]
    print("degree", cap, "rank", q, "limit", limit, "graphs", graphs,
          "starts", positions, "contexts", len(contexts), "profiles", sum(map(len, via)))


def adverse():
    # Two rebindings see two distinct vertices outside the mark.
    types = Signatures(2)
    assert types.of(assemble([(1, False)]*2), 0) != types.of(assemble([(1, False)]*3), 0)
    # The marked point is isolated and another isolate exists.
    def test(g, i):
        return not g[i] and any(i != j and not ns for j, ns in enumerate(g))
    parts = [(1, False), (1, False), (2, False)]
    g = assemble(parts)
    assert not any(test(assemble([a]), i) for a in parts for i in range(a[0]))
    assert [test(g, i) for i in range(4)] == [True, True, False, False]
    # Starts lying on a triangle. Neither connected component balances.
    g = assemble([(3, True), (3, False)])
    assert [any(g[v] & g[i] for v in g[i]) for i in range(6)] == [True]*3+[False]*3
    print("clipping, remote isolate and cancellation controls passed")


if __name__ == "__main__":
    adverse()
    for cap in range(3):
        for q in (1, 2, 3):
            control(cap, q, 12)
