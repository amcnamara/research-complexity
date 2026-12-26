"""Exhaustive positive subset tables. Run with python3 -B blocks.py."""
from itertools import combinations, product


def cells(word, labeling, width):
    return tuple(sum(word >> i & 1 for i, j in enumerate(labeling) if j == b)
                 for b in range(width))


def tag(hist, weights, modulus):
    return sum(a * w for a, w in zip(hist, weights)) % modulus


def parameters(width, gap):
    # Use a small composite alphabet even for non-unit differences.
    increments = [d for d in product(range(gap+1), repeat=width) if sum(d) == gap]
    for size in (4, 8, 16, 32, 64, 128):
        if size < len(increments):
            continue
        for tail in product(range(size), repeat=width-1):
            weights = (0, *tail)
            table = {tag(d, weights, size): d for d in increments}
            if len(table) == len(increments):
                return size, weights, table
    raise AssertionError((width, gap))


class Gates:
    """A bit position is an entire input, even away from the promise."""
    def __init__(self, m):
        self.ones = (1 << (1 << m))-1
        self.x = [sum(1 << w for w in range(1 << m) if w >> i & 1) for i in range(m)]
        self.count = 0

    def combine(self, a, b, op):
        self.count += 1
        return a & b if op == "and" else a | b

    def subset(self, labels, weights, modulus, block=None, skip=None):
        states = {(0, 0, 0): self.ones}
        for i, b in enumerate(labels):
            if i == skip:
                continue
            layer = states.copy()
            for (size, h, j), signal in states.items():
                dest = size+1, (h+weights[b]) % modulus, j+(b == block)
                take = self.combine(signal, self.x[i], "and")
                layer[dest] = self.combine(layer.get(dest, 0), take, "or")
            states = layer
        return states


def check(labels, gap):
    m = len(labels)
    width = max(labels)+1
    mod, weights, delta = parameters(width, gap)
    gates = Gates(m)
    full = gates.subset(labels, weights, mod)
    omit = [gates.subset(labels, weights, mod, skip=i) for i in range(m)]
    profiles = [gates.subset(labels, weights, mod, block=b) for b in range(width)]
    counts = [cells(w, labels, width) for w in range(1 << m)]
    sizes = [sum(h) for h in counts]
    tags = [tag(h, weights, mod) for h in counts]
    feasible = infeasible = rails = aliases = 0
    for x, t in enumerate(sizes):
        a = tags[x]
        if t+gap > m:
            continue
        assert full[t, a, 0] >> x & 1
        for y, w in enumerate(sizes):
            if w != t+gap:
                continue
            d = delta.get((tags[y]-a) % mod)
            ok = full[t, a, 0] >> y & 1
            if not ok:
                infeasible += 1
                continue
            assert d is not None
            feasible += 1
            # Both actual words have an exact one-hot baseline profile,
            # which is allowed to differ before selecting a shared context.
            for z, loss in ((x, (0,)*width), (y, d)):
                for b in range(width):
                    expected = counts[z][b]-loss[b]
                    outputs = [c for c in range(m+1)
                               if profiles[b].get((t, a, c), 0) >> z & 1]
                    assert outputs == [expected]
                for i, b in enumerate(labels):
                    if loss[b] == 0:
                        assert (omit[i].get((t, a, 0), 0) >> z & 1) == 1-(z >> i & 1)
                        rails += 1
            aliases += counts[x] != tuple(v-u for v, u in zip(counts[y], d))
    return feasible, infeasible, rails, aliases, gates.count


def selectors():
    # All labellings of the four points of the two-cube by 0,1 or don't care.
    # A descriptor denotes a monotone DNF, with a bit per possible term.
    patterns = []
    count = 0
    for labels in product((0, 1, None), repeat=4):
        good = []
        for bits in product((0, 1), repeat=4):
            out = [int(any(b and x & i == i for i, b in enumerate(bits))) for x in range(4)]
            if all(y is None or y == z for y, z in zip(labels, out)):
                good.append(bits)
        if good:
            prefix = ()
            while len(prefix) < 4:
                p = prefix+(0,)
                prefix += (int(not any(g[:len(p)] == p for g in good)),)
            assert prefix == min(good)
            patterns.append((labels, prefix))
    for pair in combinations(patterns, 2):
        for key, (labels, _) in enumerate(pair):
            # The pattern key is available in both signs. Data are positive only.
            for x, y in enumerate(labels):
                code = [any(desc[i] and (key if z else 1-key)
                            for z, (_, desc) in enumerate(pair)) for i in range(4)]
                val = int(any(bit and x & i == i for i, bit in enumerate(code)))
                assert y is None or y == val
                count += 1
    return len(patterns), count


if __name__ == "__main__":
    results = [check(tuple(i % h for i in range(m)), g)
               for m in range(4, 9) for h in (2, 3, 4) for g in (0, 1, 2, 3)]
    print("tables, feasible, rejected, rails, differing baselines, gates",
          len(results), *(sum(col) for col in zip(*results)))
    print("separable patterns, selected outputs", *selectors())
