"""Finite test, restricted to the four-vertex cube. No general input interface."""
from collections import Counter
from itertools import permutations, product

V = range(4)
maps = tuple(product(V, repeat=4))


def row_weights():
    """Count ordered, distinct live names and zero-padded unused fields."""
    weights = Counter()
    for k in (0, 1, 2):
        for names in permutations(range(2), k):
            for table in product(range(2), repeat=1 << k):
                weights[tuple(table[sum((x >> i & 1) << j for j, i in enumerate(names))]
                              for x in V)] += 1
    assert len(weights) == 16 and weights.total() == 42
    return weights


def orbit(f):
    x = [0]
    for _ in V:
        x.append(f[x[-1]])
    return tuple(x)


weights = row_weights()
catalogue = Counter()
for f in maps:
    catalogue[orbit(f)] += (weights[tuple(x & 1 for x in f)]
                            * weights[tuple(x >> 1 for x in f)])
assert catalogue.total() == 42**2
masses = [Counter() for _ in range(5)]
for x, w in catalogue.items():
    for j in range(5):
        masses[j][x[:j+1]] += w


def prefix_count(x, i):
    return masses[i][x[:i+1]]


def test(P, j, u, v):
    if P[v] != u:
        return False
    for _ in range(j):
        if v == 0:
            return False
        v = P[v]
    return v == 0


def check_batch(P, x, t, b):
    scale = 1 << b
    first = []
    left = 0
    for j in range(1, 5):
        if scale * prefix_count(x, j) <= prefix_count(x, left):
            first.append((j, x[j-1], x[j]))
            left = j
    assert len(first) * b <= 20
    flags = [test(P, *entry) for entry in first]
    assert flags == [j <= t for j, _, _ in first]
    reply = sum(flags)
    i, _, v = ([(0, 0, 0)] + first)[reply]
    j, _, w = (first + [(5, 0, 0)])[reply]
    assert i <= t < j
    whole = prefix_count(x, i)
    lo = sum(c for u, c in masses[j-1].items()
             if u[:i+1] == x[:i+1] and u < x[:j])
    assert whole < scale * prefix_count(x, j-1)
    last = (scale * lo + whole - 1) // whole
    assert 0 <= last < scale

    # Decode from the first record, reply, final integer and P only.
    recovered = [v]
    for _ in range(i):
        recovered.append(P[recovered[-1]])
    recovered = tuple(reversed(recovered))
    size = masses[i][recovered]
    assert size == whole
    rank = last * size // scale
    for step in range(i+1, j):
        for z in V:
            child = recovered + (z,)
            if rank < masses[step][child]:
                recovered = child
                break
            rank -= masses[step][child]
        else:
            raise AssertionError("rank outside the interval")
    if j != 5:
        recovered += (w,)
    assert recovered == x[:j+1]
    k = next(l for l in range(i, len(recovered)-1)
             if P[recovered[l+1]] != recovered[l])
    assert k == t and recovered[k] & 1 == x[t] & 1
    return not first, reply == len(first), reply > 0


def run():
    counts = Counter()
    for S, P in product(maps, repeat=2):
        if not S[0] or P[0] or P[S[0]]:
            counts["invalid"] += 1
            continue
        tails = {u for u in V if P[S[u]] == u}
        heads = {S[u] for u in tails}
        ends = (heads ^ tails) - {0}
        if len(ends) != 1:
            counts["extra"] += 1
            continue
        x = orbit(S)
        t = next(i for i in range(4) if x[i] not in tails)
        assert ends == {x[t]}
        counts["red" if x[t] & 1 else "blue"] += 1
        counts["loop"] += any(u == S[u] for u in tails)
        counts["isolate"] += bool(set(V) - (heads | tails))
        for j in range(1, 5):
            assert test(P, j, x[j-1], x[j]) == (j <= t)
        for b in range(1, 13):
            empty, sentinel, positive = check_batch(P, x, t, b)
            counts["checks"] += 1
            counts["empty"] += empty
            counts["sentinel"] += sentinel
            counts["positive"] += positive
    assert counts["red"] + counts["blue"] + counts["invalid"] + counts["extra"] == 4**8
    return dict(counts)


if __name__ == "__main__":
    print(run())
