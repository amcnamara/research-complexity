"""Independent finite checks for the fixed-table width argument."""

from collections import Counter
from itertools import product
from math import comb


def leaf_limit(depth, width):
    return sum(comb(depth, j) for j in range(min(depth+1, width)))


def audit_graph(layers):
    """A layer maps labels to either one successor or both test successors."""
    live = {0: 0}
    width = 1
    tests = []
    leaves = 0
    merged = 0
    for t, layer in enumerate(layers):
        reached = {}
        fathers = set()
        for s, cost in live.items():
            children = layer[s]
            mark = len(children) == 2
            if mark:
                tests.append((t, s))
            for child in children:
                # First arrival supplies a tree edge. Compute the depth over
                # the entire DAG separately, including all later arrivals.
                if child not in reached:
                    fathers.add(s)
                else:
                    merged += 1
                reached[child] = max(reached.get(child, 0), cost + mark)
        leaves += len(live) - len(fathers)
        live = reached
        width = max(width, len(live))
    leaves += len(live)
    depth = max(live.values())
    assert leaves <= leaf_limit(depth, width)
    assert len(tests) <= depth * leaves
    return tests, width, depth, leaves, merged


def graphs():
    # Two state labels, four steps, root 0. Ignore the order of two
    # successors, retain repeated destinations and dead slots.
    options = [(0,), (1,), (0, 0), (0, 1), (1, 1)]
    pairs = list(product(options, repeat=2))
    count = early = tight = 0
    for root, a, b, c in product(options, pairs, pairs, pairs):
        _, w, d, leaves, _ = audit_graph(((root,), a, b, c))
        count += 1
        early += leaves > w
        tight += w == 2 and d == 4 and leaves == leaf_limit(d, w)
    assert count == 78125 and min(early, tight) > 0
    print(f"graphs={count} more_leaves_than_width={early} tight_depth4_width2={tight}")


def program(n, seed):
    """Construct a full decision tree, merging identical suffixes by layer."""
    h = 1 << n
    length = h + 2*n
    layer = [[] for _ in range(length)]
    keys = [{} for _ in layer]
    # The three consecutive fields in z are little-endian x, i, V.
    first = 2*n + seed % h
    head = seed % n
    rest = [k for k in range(n) if k != head]
    cells = [w for w in range(2*n, length) if w != first]
    together = [n+head] + [w for k in rest for w in (k, n+k)]
    apart = rest + list(range(2*n-1, n-1, -1))

    def grow(t, z):
        x, i, v = z % h, (z >> n) % h, z >> (2*n)
        if t == length:
            truth = (v >> i) & 1 if i == x else 0
            # A different seed fails for each selected address class and
            # for each class of highest unequal coordinate.
            fault = i if i == x else (i ^ x).bit_length()-1
            return truth ^ int(fault % 3 == seed)
        if t == 0:
            w = first
        elif t == 1:
            w = head
        elif ((z >> first) ^ (x >> head)) & 1:
            # Finish the table backwards before comparing the addresses.
            w = cells[1-t] if t < h+1 else together[t-h-1]
        elif t <= 2*n:
            w = apart[t-2]
        else:
            # Both addresses are now known. Rotate by the second one.
            w = cells[(t-2*n-1+i) % len(cells)]
        gate = w, grow(t+1, z), grow(t+1, z | (1 << w))
        if gate not in keys[t]:
            keys[t][gate] = len(layer[t])
            layer[t].append(gate)
        return keys[t][gate]

    root = grow(0, 0)
    assert root == 0
    return layer


def direct(layers, z):
    state = 0
    order = []
    for layer in layers:
        w, low, high = layer[state]
        order.append(w)
        state = high if (z >> w) & 1 else low
    assert sorted(order) == list(range(len(layers)))
    return state, tuple(order)


def encode(n, layers, v):
    """Report only coordinate labels and destinations. Keep all merges."""
    restricted = [[(lo, hi) if w < 2*n else ((lo, hi)[(v >> (w-2*n)) & 1],)
                   for w, lo, hi in layer] for layer in layers]
    nodes, width, depth, leaves, merges = audit_graph(restricted)
    assert depth == 2*n
    slots = {node: j for j, node in enumerate(nodes)}

    def skip(t, s):
        while t < len(layers):
            children = restricted[t][s]
            if len(children) == 2:
                return slots[t, s]
            s, = children
            t += 1
        return -1-s  # terminals -1 and -2

    rows = [(layers[t][s][0] % n, tuple(skip(t+1, y) for y in restricted[t][s]))
            for t, s in nodes]
    return (skip(0, 0), rows), (width, leaves, merges)


def decode(n, report, address):
    destination, rows = report
    for _ in range(2*n):
        assert 0 <= destination < len(rows)
        j, edge = rows[destination]
        destination = edge[(address >> j) & 1]
    assert destination in (-1, -2)
    return -1-destination


def mixture(n):
    h = 1 << n
    machines = [program(n, seed) for seed in range(3)]
    hits = Counter()
    orders = set()
    failures = [0]*3
    widths = [max(map(len, p)) for p in machines]
    peak = early = merges = 0
    for v in range(1 << h):
        messages = []
        for p in machines:
            m, (w, leaves, count) = encode(n, p, v)
            messages.append(m)
            peak = max(peak, len(m[1]))
            early += leaves > w
            merges += count
        for x, i in product(range(h), repeat=2):
            z = x + (i << n) + (v << (2*n))
            truth = int(x == i and ((v >> i) & 1))
            success = 0
            for seed, p in enumerate(machines):
                answer, order = direct(p, z)
                orders.add(order)
                if x == i:
                    assert decode(n, messages[seed], i) == answer
                    failures[seed] += answer != truth
                success += answer == truth
            hits[success] += 1
    inputs = 1 << (2*n+h)
    assert hits == {2: inputs}
    assert sum(failures) == h * (1 << h)
    if n == 3:
        assert min(failures) > 0 and max(failures)*3 > sum(failures)
        assert merges > 0 and early > 0
    print(f"n={n} inputs={inputs} seeds=3 widths={widths} orders={len(orders)} "
          f"diagonal_errors={failures} peak_tests={peak} reports_with_early_leaves={early}")


def arithmetic():
    for n in range(1, 257):
        d = 2*n
        partial = 0
        for w in range(1, d+2):
            partial += comb(d, w-1)
            assert partial * 8**d <= 8**(w-1) * 9**d
            k = d * partial
            assert k+2 <= 1 << (4*n)
            # Compare (1) with (6) exactly by clearing powers of two.
            if (1 << n) <= 468*n*n*partial:
                assert (1 << n) <= (468*n*n)**2 << (6*(w-1))
    print("Weighted leaf and growth calculations passed through n=256.")


if __name__ == "__main__":
    graphs()
    for bits in (1, 2, 3):
        mixture(bits)
    arithmetic()
