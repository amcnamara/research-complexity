"""Exhaustive stress test of the proof on small exact adaptive programs.

Wire numbers encode x, i and V as three consecutive little-endian fields.
Construct a full tree, coalesce identical suffixes at each layer, then
audit the resulting branching program on every input, including x != i.
"""

from collections import defaultdict


def build(n):
    h = 1 << n
    size = 2*n + h
    # Only the already read prefix is used to choose each next wire.
    paired = [w for k in range(n) for w in (k, n+k)]
    cells = list(range(2*n + 1, size))
    layers = [[] for _ in range(size)]
    ids = [{} for _ in layers]

    def grow(t, z):
        if t == size:
            x = z & (h-1)
            i = (z >> n) & (h-1)
            return ((z >> (2*n + i)) & 1) if x == i else 0
        if t == 0:
            w = 2*n  # V[0]
        elif z & (1 << (2*n)):
            # V[0]=1. Finish the table in reverse, then compare in pairs.
            w = cells[-t] if t < h else paired[t-h]
        elif t <= 2*n:
            # V[0]=0. First ask x[0]. Then finish x first or read pairs.
            w = t-1 if t > 1 and z & 1 else paired[t-1]
        else:
            # Both addresses now known. Rotate the remaining cells by i.
            i = (z >> n) & (h-1)
            w = cells[(i + t-2*n-1) % len(cells)]
        node = w, grow(t+1, z), grow(t+1, z | (1 << w))
        if node not in ids[t]:
            ids[t][node] = len(layers[t])
            layers[t].append(node)
        return ids[t][node]

    root = grow(0, 0)
    assert root == 0
    return layers


def audit(n):
    h = 1 << n
    layers = build(n)
    size = len(layers)
    orders = set()
    past = {}
    groups = defaultdict(lambda: defaultdict(set))
    runs = {}
    for z in range(1 << size):
        x, i, v = z % h, (z >> n) % h, z >> (2*n)
        state = seen = 0
        run, order = [], []
        for t, layer in enumerate(layers):
            node = t, state
            assert past.setdefault(node, seen) == seen
            if x == i:
                u = (seen | (seen >> n)) % h
                run.append((state, u))
                groups[node][x & u].add(v)
            w, low, high = layer[state]
            assert not (seen >> w) & 1
            seen |= 1 << w
            order.append(w)
            state = high if (z >> w) & 1 else low
        assert seen == (1 << size) - 1
        assert state == ((v >> i) & 1 if x == i else 0)
        orders.add(tuple(order))
        if x == i:
            runs[v, x] = run

    def predict(t, state, y):
        z = y | (y << n)  # diagonal suffix and zero table
        for layer in layers[t:]:
            w, low, high = layer[state]
            state = high if (z >> w) & 1 else low
        return state

    first_cover = [n+1] * (1 << h)
    merged = live = covered = 0
    for node, restrictions in groups.items():
        seen = past[node]
        u = (seen | (seen >> n)) % h
        table = seen >> (2*n)
        merged += len(restrictions) > 1
        for alpha, tables in restrictions.items():
            cube = [y for y in range(h) if y & u == alpha]
            assert len(cube) == 1 << (n - u.bit_count())
            if any(not (table >> y) & 1 for y in cube):
                live += 1
                assert len(restrictions) == 1
                continue
            covered += 1
            assert len(tables) <= 1 << (h-len(cube))
            for y in cube:
                assert {(v >> y) & 1 for v in tables} == {predict(*node, y)}
            for v in tables:
                first_cover[v] = min(first_cover[v], u.bit_count())

    separated = collisions = unequal = 0
    for v in range(1 << h):
        assert first_cover[v] == (0 if v & 1 else n)
        for d in range(1, n+1):
            t, a = min((t, a) for a in range(h)
                       for t, (_, u) in enumerate(runs[v, a]) if u.bit_count() == d)
            assert max(runs[v, b][t][1].bit_count() for b in range(h)) == d
            u = runs[v, a][t][1]
            family = [a] + [a ^ (1 << j) for j in range(n) if (u >> j) & 1]
            states = {runs[v, b][t][0] for b in family}
            for k, b in enumerate(family):
                for c in family[:k]:
                    assert (b ^ c) & runs[v, b][t][1] & runs[v, c][t][1]
            if d < first_cover[v]:
                separated += 1
                assert len(states) == d+1
                unequal += len({runs[v, b][t][1] for b in family}) > 1
            elif len(states) < d+1:
                collisions += 1
    if n >= 3:
        assert min(merged, live, covered, separated, collisions, unequal) > 0
        # On the all-ones table, the histories for 0 and 1 coalesce after
        # the first comparison. At depth two they still share a state.
        all_ones = (1 << h) - 1
        assert runs[all_ones, 0][h+3] == runs[all_ones, 1][h+3]
    print(f"n={n} inputs={1 << size} orders={len(orders)} width={max(map(len, layers))}"
          f" merged_nodes={merged} live_pairs={live} covered_pairs={covered}"
          f" separated={separated} unequal={unequal} collisions={collisions}")


if __name__ == "__main__":
    for bits in range(1, 4):
        audit(bits)
    for bits in range(4, 4097):
        depth = bits - (bits-1).bit_length() - 1
        assert 1 <= depth < bits
        limit = 1 << (1 << (bits-depth))
        assert ((1 << bits) + 2*bits + 1) * depth * (1 << depth) < limit
    print("Depth inequality passed for 4 through 4096.")
