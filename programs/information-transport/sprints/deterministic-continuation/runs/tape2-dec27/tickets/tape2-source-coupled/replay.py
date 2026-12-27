"""Finite graph and marker tests for coupled replay. No truth-table decision."""

from collections import Counter, defaultdict, deque
from itertools import product


def lift(k, r, extra, layers):
    """An edge path is kept from the root block pair to the final sites."""
    paths = [((u, v),) for u in range(k) for v in range(k)]
    for line in layers:
        assert len(line) == len(paths)
        following = []
        for path, shift in zip(paths, line):
            u, v = path[-1]
            assert 0 <= shift < extra
            for digit in range(r):
                following.append(path + ((r * u + digit, (r + extra) * v + digit + shift),))
        paths = following
    return paths


def routing(k, r, extra, layers, paths):
    left, right = r**len(layers), (r + extra)**len(layers)
    rows = sorted(paths, key=lambda e: ((e[0][1] - e[0][0]) % k, e[-1][0]))
    lookup = defaultdict(list)
    for path in rows:
        u, v = path[0]
        lookup[u, v].append(path[-1])
    sweeps = []
    for t in range(k):
        # Full right passes in two pieces, including all holes.
        passed = []
        for blocks in (range(t, k), range(t)):
            for v in blocks:
                image = dict((b, a) for a, b in lookup[(v - t) % k, v])
                assert len(image) == left
                for site in range(right):
                    b = v * right + site
                    if b in image:
                        passed.append((image[b], b))
        assert len(passed) == k * left
        assert [x for x, _ in passed] == list(range(k * left))
        sweeps.extend(passed)
    assert sweeps == [e[-1] for e in rows]


def cycle(paths):
    """Shortest path around each edge with that edge absent, hence exact girth."""
    adj = defaultdict(list)
    for i, path in enumerate(paths):
        a, b = path[-1]
        adj[0, a].append(((1, b), i))
        adj[1, b].append(((0, a), i))
    best = None
    for i, path in enumerate(paths):
        start, end = (0, path[-1][0]), (1, path[-1][1])
        seen = {start}
        queue = deque([(start, [])])
        while queue:
            x, route = queue.popleft()
            if x == end:
                result = route + [i]
                if best is None or len(result) < len(best):
                    best = result
                break
            for y, j in adj[x]:
                if j != i and y not in seen:
                    seen.add(y)
                    queue.append((y, route + [j]))
    return best


def marker():
    # Scaled graph. For one bit per row and one check, the local check is parity.
    lines = ("011101110", "110111100001001000011110001000011011")
    table = [list(map(int, line)) for line in lines]
    aligned = [[0] * len(line) for line in table]
    for layers, girth in ((aligned, 4), (table, 8)):
        paths = lift(3, 4, 2, layers)
        routing(3, 4, 2, layers, paths)
        witness = cycle(paths)
        assert len(witness) == girth
        # All terminal rows are free before the marker reports. A nonzero
        # support passing both sets of parities must contain a cycle.
        counts = [Counter(p[-1][side] for p in paths) for side in (0, 1)]
        for side in (0, 1):
            assert all(v == 2 for v in Counter(paths[i][-1][side] for i in witness).values())
            # On either reader alone, flipping two bits at one check passes.
            assert max(counts[side].values()) == 3
        print("sites used, rows, minimum joint parity support, witness",
              [len(c) for c in counts], len(paths), girth, witness)


def ceil_log(n):
    assert n >= 1
    return (n - 1).bit_length()


def cost(parent, child, a):
    return min(a, ceil_log((parent + child - 1) // child))


def all_subsets():
    layers = ((0, 1, 1, 0), (0, 1, 1, 0, 0, 0, 1, 1))
    paths = lift(2, 2, 2, layers)
    routing(2, 2, 2, layers, paths)
    # Small parameters for the recursion, not the asymptotic tail inequality.
    q, a, b, h = 4, 3, 1, 2
    events, boundary, both = 0, 0, 0
    for mask in range(1, 1 << len(paths)):
        selected = [p for i, p in enumerate(paths) if (mask >> i) & 1]
        size = len(selected)
        w = [[Counter(p[j][side] for p in selected) for j in range(h + 1)]
             for side in (0, 1)]
        incident = sum(len(side[-1]) for side in w)
        supported = [all(v % 2 == 0 for v in side[-1].values()) for side in w]
        both += int(all(supported))
        boundary += int(any(supported))
        hits = [0] * h
        for path in selected:
            total = [0, 0]
            rank = q
            for j in range(h):
                costs = []
                for side in (0, 1):
                    before = w[side][j][path[j][side]]
                    after = w[side][j + 1][path[j + 1][side]]
                    fee = cost(before, after, a)
                    assert (1 << fee) * after <= 2 * before
                    costs.append(fee)
                    total[side] += fee
                rank = max(b, rank + 1 - a + min(a, sum(costs)))
                hits[j] += int(rank == b)
            assert max(total) <= ceil_log(size) + h
        assert max(hits) <= (1 << b) * incident
        assert size * a * h <= size * (q + 3 * h + 2 * ceil_log(size)) + a * sum(hits)
        events += sum(hits)
    print("nonempty subsets, floor events, one or both, both",
          (1 << len(paths)) - 1, events, boundary, both)


def choices(n, a):
    for fees in product(range(a + 1), repeat=n):
        if all(fees.count(j) <= 1 << j for j in range(a)):
            yield fees


def eligible():
    # Check existential membership per parent, allowing many competing
    # children. Compare the exact shift count to the sum over cost pairs.
    a, b, r, extra = 2, 1, 4, 2
    trials = 0
    ll, rr = list(choices(r, a)), list(choices(r + extra, a))
    for left, right in product(ll, rr):
        for old, k in ((3, 3), (3, 2), (4, 2)):
            actual = sum(any(max(b, old + 1 - a + min(a, left[i] + right[i + s])) <= k
                             for i in range(r)) for s in range(extra))
            pairs = sum(1 << (u + v) for u in range(a) for v in range(a - u)
                        if old <= k - 1 + a - u - v
                        and u in left and v in right)
            assert actual <= pairs
            trials += 1
    print("eligibility tests", trials)


def large():
    # Use only logs of the address scales. No materialization of Q.
    for power in (24, 26, 28):
        m = 1 << power
        # q=2^m, h=6q/m exactly. Compare integers after scaling by m/q.
        a, b = 19 * m // 20, m - power // 2
        assert m == 1 << (2 * (m - b))
        assert m - a - 2 * ceil_log(a + 1) - 2 >= (m + 39) // 40
        # The child lists and the threshold fit in q bits each.
        assert ceil_log(2 * m + 3 + ceil_log(a + 1)) <= m - a
        assert ceil_log(m + 3) <= m
        scaled_bits = 16 * m + 6 * ceil_log(a + 1)
        assert m**2 > 40 * scaled_bits * (1 << (m - b + 1))
        assert ceil_log(104 * m) <= m
        assert 11 * m + 36 + 1 <= 12 * a <= 12 * m
        print("rounding checks passed for log2(m)", power)


if __name__ == "__main__":
    marker()
    all_subsets()
    eligible()
    large()
