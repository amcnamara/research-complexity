"""Finite verification for paths.md on an eight-wire Beneš network."""
from itertools import combinations, permutations

B = Q = 4
N = 2 * B
STEPS = (1, 2, 4, 2, 1)
P = 100


def partial():
    for size in range(B+1):
        for rows in combinations(range(B), size):
            for cols in permutations(range(B), size):
                assignment = dict(zip(rows, cols))
                yield tuple(assignment.get(i, -1) for i in range(B))


def extend(a):
    # Real outputs that lack an input get pairwise distinct dummy inputs.
    start = tuple(x if x >= 0 else B+i for i, x in enumerate(a))
    return start + tuple(sorted(set(range(N))-set(start)))


def routing(perm):
    """Check the classical two-color recursion, outputs indexed first."""
    n = len(perm)
    assert n in (2, 4, 8) and sorted(perm) == list(range(n))
    if n == 2:
        return [perm]
    colors = {}
    for i in range(n):
        if i in colors:
            continue
        todo = [(i, 0)]
        while todo:
            row, bit = todo.pop()
            if row in colors:
                assert colors[row] == bit
                continue
            colors[row] = bit
            todo.extend([(row ^ 1, 1-bit), (perm.index(perm[row] ^ 1), 1-bit)])
    enter, leave = [None]*n, [None]*n
    inner = [[None]*(n//2) for _ in range(2)]
    for i, x in enumerate(perm):
        bit = colors[i]
        enter[(x & ~1) | bit] = x
        leave[i] = (i & ~1) | bit
        inner[bit][i//2] = x//2
    small = [routing(p) for p in inner]
    layers = [tuple(enter)]
    for left, right in zip(*small):
        layers.append(tuple(u for x, y in zip(left, right) for u in (2*x, 2*y+1)))
    return layers + [tuple(leave)]


def route_inputs(layers):
    pos = tuple(range(N))
    for mask, layer in zip(STEPS, layers, strict=True):
        assert sorted(layer) == list(range(N))
        assert all(i ^ src in (0, mask) for i, src in enumerate(layer))
        pos = tuple(pos[src] for src in layer)
    return pos


def path(layers, row):
    # Backtrack a particular exit on one copy.
    for h in reversed(range(len(layers))):
        previous = layers[h][row]
        yield h, row, previous
        row = previous


def replay():
    planes = {a: routing(extend(a)) for a in partial()}
    assert all(route_inputs(layers) == extend(a) for a, layers in planes.items())
    # The predictor need not implement valid switches.
    pred = {(h, k): k ^ (mask if (h+k) % 3 else 0)
            for h, mask in enumerate(STEPS) for k in range(N)}
    encodings = set()
    for a, layers in planes.items():
        rows = tuple(i for i, x in enumerate(a) if x >= 0)
        mistakes = tuple(src != pred[h, k] for i in rows for h, k, src in path(layers, i))
        it = iter(mistakes)
        for i in rows:
            k = i
            for h in reversed(range(len(layers))):
                k = pred[h, k] ^ (STEPS[h] if next(it) else 0)
            assert k == a[i]
        encodings.add((rows, mistakes))
    assert len(encodings) == len(planes)
    e = 2*Q*(2*N + 2*N*len(STEPS))
    vertices = 2 + 2*Q*N*(len(STEPS)+1)
    gates = 2*Q*N*len(STEPS) + 2*Q*N-1
    assert gates == e-vertices+1
    nvalues = nslopes = 0
    for a, routing_a in planes.items():
        for j in range(Q):
            weight = [2 + (i+3*j) % 7 for i in range(B)] + [0]*B
            # Check all strict comparisons, best path values and active row slopes.
            origins = list(range(N))
            residuals = {}
            for h, layer in enumerate(routing_a):
                for k, src in enumerate(layer):
                    bad = src ^ STEPS[h]
                    u, v = origins[src], origins[bad]
                    assert weight[u] > weight[v]-P
                    if u < B:
                        assert u != v
                    residuals[h, k] = (u, v)
                origins = [origins[src] for src in layer]
            assert all(weight[origins[i]] == (weight[a[i]] if a[i] >= 0 else 0)
                       for i in range(B))
            assert all(weight[origins[i]]-P < 0 for i in range(B, N))
            for b, routing_b in planes.items():
                for i in range(B):
                    # A losing route pays the same number of penalties on both copies.
                    trail = list(path(routing_b, i))
                    miss = [(h, k) for h, k, src in trail if src != routing_a[h][k]]
                    left = weight[origins[i]]
                    right = weight[extend(b)[i]]
                    blank = -len(miss)*P
                    plus = blank + right - left
                    assert plus <= 0 and blank <= 0 and blank-plus == left-right
                    assert sum(weight[u]-weight[v] for u, v in
                               (residuals[z] for z in miss)) == left-right
                    nvalues += 1
                    # For every input unit direction only the plus bank varies.
                    # A backward path contributes one exactly on its rejected arcs.
                    for c in range(B):
                        assert sum((u == c)-(v == c) for u, v in
                                   (residuals[z] for z in miss)) == (a[i] == c)-(b[i] == c)
                        nslopes += 1
    print("partial matchings, path dimension, maxima", len(planes), e-vertices+1, gates)
    print("off-row values and within-column derivative entries", nvalues, nslopes)
    # Find a path for the same endpoints that changes across global assignments.
    paths = {}
    for a, layers in planes.items():
        for i, x in enumerate(a):
            if x >= 0:
                paths.setdefault((i, x), set()).add(tuple(path(layers, i)))
    assert max(map(len, paths.values())) > 1
    print("maximum routes at one matched address", max(map(len, paths.values())))


if __name__ == "__main__":
    replay()
