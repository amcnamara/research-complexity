"""Move the singleton repeatedly, with radius-one type counts close to saturation."""
from collections import Counter
from itertools import combinations, permutations
from checks import component, graph, pairs, path, union


def kind(g, centre, mark):
    # Minimize over at most six orders, retaining the induced edges.
    return min((len(p), centre == mark, tuple(x == mark for x in p),
                tuple(b in g[a] for a, b in combinations(p, 2)))
               for p in permutations(g[centre]))


def change(g, mark, t, cap):
    base = Counter(kind(g, v, None) for v in range(len(g)))
    out = Counter({k: min(v, cap) for k, v in base.items()})
    ball = component(g, mark, 2)
    for x in {0} | ball[0]:
        out[kind(ball, x, None)] -= 1
        out[kind(ball, x, 0)] += 1
    assert min(out.values()) >= 0
    return {k: min(t, v) for k, v in out.items() if v}


def actual(g, mark, t):
    table = Counter(kind(g, v, mark) for v in range(len(g)))
    return {k: min(t, v) for k, v in table.items()}


def star_case():
    k33 = graph(6, [(a, b) for a in range(3) for b in range(3, 6)])
    cube = graph(8, [(a, a ^ bit) for a in range(8) for bit in (1, 2, 4)])
    star = kind(k33, 0, None)
    t, v = 2, 4
    trials = misses = 0
    for core in (k33, cube, union(k33, cube)):
        g = union(core, path(3), graph(3))
        for mark in [*range(len(g)), *reversed(range(len(g)))]:
            want = actual(g, mark, t)
            assert change(g, mark, t, t+v) == want
            wrong = change(g, mark, t, t+v-1)
            assert (wrong != want) == (mark < len(core))
            if wrong != want:
                assert (want[star], wrong[star]) == (2, 1)
                misses += 1
            trials += 1
    print("marked tables", trials, "one-less failures", misses)


def two_names():
    # theta: two distinct unmarked isolates exist. Use the original graph at every mark.
    isolated = kind(graph(1), 0, None)
    for i in (2, 3, 4):
        g = union(graph(i), pairs(16))
        votes = []
        for u in range(len(g)):
            direct = any(not g[x] and not g[y] and u != x and u != y
                         for x, y in combinations(range(len(g)), 2))
            assert direct == (change(g, u, 2, 6).get(isolated, 0) == 2)
            assert direct == (min(i, 3) - int(not g[u]) >= 2)
            votes.append(int(direct))
        assert sum(votes) == (16 if i == 2 else len(g))
        print("isolates", i, "marked isolate and endpoint", votes[0], votes[-1],
              "successes", sum(votes))


if __name__ == "__main__":
    star_case()
    two_names()
