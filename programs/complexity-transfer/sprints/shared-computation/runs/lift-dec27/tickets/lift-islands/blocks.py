"""Replay the deterministic parts of the supercritical comparison."""
from itertools import product, combinations


def paths(a, b, h):
    for right in combinations(range(h), b-a):
        yield tuple([a] + [a+sum(s <= t for s in right) for t in range(h)])


def bracket(h):
    count = 0
    # Seed 0. All open-pattern choices in its cone beyond the seed.
    sites = [(i, j) for i in range(1, h+1) for j in range(i+1)]
    for code in range(1 << len(sites)):
        opened = {site for i, site in enumerate(sites) if code >> i & 1}
        def reach(start):
            points = set(start)
            for i in range(1, h+1):
                # Outside the seed cone give the backward path every option.
                points = {k for j in points for k in (j, j+1)
                          if k < 0 or k > i or (i, k) in opened}
            return points
        seed = reach([0])
        if seed:
            back = reach(range(-h, h+1))
            assert {k for k in back if min(seed) <= k <= max(seed)} == seed
            count += 1
    return count


def band(h, gap, offset, subset, routes):
    # Two possible parents, three targets. Bit tables for all 32 inputs.
    starts = [0, gap]
    ends = [offset+j*gap for j in range(3)]
    bits = [sum(((i >> j) & 1) << i for i in range(32)) for j in range(5)]
    places = {}
    tests = {}
    joins = repeated = 0

    def put(t, x, k):
        nonlocal joins
        if (t, x) in places:
            assert places[t, x] == k
            joins += 1
        places[t, x] = k

    edge = iter(routes)
    for i, source in enumerate(starts):
        children = [(j, next(edge)) for j in (i, i+1) if j in subset]
        if len(children) == 2:
            (_, p), (_, q) = children
            same = [t for t in range(h) if p[t] == q[t]]
            fork = same[-1]
            repeated += (len(same) < fork+1)
            for t in range(fork+1):
                put(t, p[t], i)
        else:
            fork = 0
            put(0, source, i)
        vertex = (fork, children[0][1][fork] if children else source)
        assert vertex not in tests
        tests[vertex] = i
        for j, path in children:
            assert path[0] == source and path[-1] == ends[j]
            for t in range(fork+1, h+1):
                put(t, path[t], j+2)

    value = {v: bits[b] for v, b in places.items()}
    for (t, x), bit in value.items():
        if t == h:
            continue
        fail = bit & ~value.get((t+1, x), 0) & ~value.get((t+1, x+1), 0)
        if fail:
            i = tests[t, x]
            want = bits[i]
            for j in (i, i+1):
                if j in subset:
                    want &= ~bits[j+2]
            assert not (fail & ~want)
    return joins, repeated


def routes():
    count = overlaps = rejoin = 0
    for h, gap, offset in [(4, 2, 1), (5, 3, 1), (6, 4, 1), (7, 4, 1), (8, 5, 2)]:
        assert offset < gap and offset+2*gap > h
        for m in range(8):
            subset = {j for j in range(3) if m >> j & 1}
            choices = [list(paths(i*gap, offset+j*gap, h)) for i in (0, 1)
                       for j in (i, i+1) if j in subset]
            for choice in product(*choices):
                j, r = band(h, gap, offset, subset, choice)
                overlaps += bool(j)
                rejoin += bool(r)
                count += 1
    assert overlaps and rejoin
    print("bands, shared arrivals, repeated prefix meetings", count, overlaps, rejoin)


if __name__ == "__main__":
    print("nonempty seed patterns", sum(bracket(h) for h in range(1, 5)))
    routes()
