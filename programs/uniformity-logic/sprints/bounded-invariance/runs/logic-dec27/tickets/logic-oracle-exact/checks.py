"""Small finite controls for the clock, adaptive transcript count and packing."""

from collections import Counter, defaultdict
from itertools import combinations, product


def timer(k, depth):
    # Each signal sees the old head position, including simultaneous carries.
    pos = [0] * depth
    direction = [1] * depth
    for tick in range(1, (k + 2) ** depth + 1):
        old = pos.copy()
        for i, cell in enumerate(old):
            step = direction[i]
            if cell + step in range(k + 2):
                pos[i] += step
                break
            direction[i] *= -1
        else:
            return tick
    raise AssertionError("no last carry")


def trace(width, u):
    """Return decrement and final underflow cost from actual head movements."""
    tape = [(u >> i) & 1 for i in range(width)] + [None]
    head = ticks = 0
    while True:
        while tape[head] == 0:
            tape[head] = 1
            head += 1
            ticks += 1
        if tape[head] is None:
            assert head == width
            return ticks + 1  # legal accepting stay
        tape[head] = 0
        ticks += 1  # switch to return
        while head:
            head -= 1
            ticks += 1
        ticks += 1  # switch to decrement


def offset(k):
    return (k + 2) ** 10 + (k * k + k + 1) + 3 * k + 7


def length_cap(k):
    return ((k*k + k + 1) << (k*k)) // 16


def clocks():
    timers = counters = totals = endpoints = 0
    for depth in range(1, 5):
        for k in range(9):
            assert timer(k, depth) == (k + 2) ** depth
            timers += 1
    for k in range(1, 11):
        length = k * k + k + 1
        last = 0
        for u in range(1 << k):
            cost = trace(k, u)
            assert cost == 4 * u - 2 * u.bit_count() + k + 1
            assert cost > last
            last = cost
            counters += 1
            for r in range(4):
                w = 2 * u.bit_count() + r
                time = (2*k + 3) + (k+2)**10 + (length + 2) + (w + 1) + cost
                assert time == offset(k) + 4*u + r
                totals += 1
    # Large sizes use arithmetic at both edges, without running the long timer.
    for k in range(64, 257):
        size = 1 << k
        assert offset(k) < size
        assert 8*k**4 + 6*k**2 + 3 <= size//4  # includes variant summary bits
        for limit in (size, 1 << (k*k - k), length_cap(k)):
            m = (limit.bit_length() - 1).bit_length() - 1
            assert sum(1 << i for i in range(m+1)) <= 2*(limit.bit_length()-1)
        assert (k*k+k+1) + 1 <= (k+1)**2
        for x in [*range(8), *range(size-8, size)]:
            n = size + x
            u, r = divmod(n - offset(k), 4)
            assert 0 <= u < size and 0 <= r < 4
            assert 2*u.bit_count() + r + 1 <= (k+1)**2
            assert (n+1).bit_length() >= k+1  # ceiling of log2(n+2)
            endpoints += 1
    print("timers", timers, "counters", counters, "totals", totals, "edges", endpoints)


def adaptive():
    """All full binary query trees of depth two on two rows with two slots."""
    n = r = q = 2
    queries = list(product(range(n), range(r)))
    rows = list(product((0, 1), range(r)))
    trees = traces = bounds = 0
    for root, left, right in product(queries, repeat=3):
        trees += 1
        decoded = {}
        leaves = defaultdict(list)
        for block in product(rows, repeat=n):
            traces += 1
            answers = []
            first = []
            seen = set()
            i, y = root
            for step in range(q):
                hit = block[i] == (1, y)
                if hit and i not in seen:
                    first.append(step)
                    seen.add(i)
                answers.append(hit)
                i, y = right if hit else left
            key = tuple(first)
            word = tuple(answers)
            assert decoded.setdefault(key, word) == word
            leaves[word].append(tuple(b for b, _ in block))
        # Any partial output with at least a predictions can drop extras.
        # Optimize each realized leaf separately, including the choice of rows.
        for a in range(n + 1):
            best = 0
            for outcomes in leaves.values():
                best += max(max(Counter(tuple(bits[i] for i in subset)
                                        for bits in outcomes).values())
                            for subset in combinations(range(n), a))
            assert best * r**q <= 2**(n-a) * r**n * (r+1)**q
            bounds += 1
    print("adaptive trees", trees, "traces", traces, "count bounds", bounds)


def packed():
    groups = pairs = lookups = 0
    for h in range(1, 10):
        size = 1 << h
        costs = [trace(h, j) for j in range(size)]
        for actual in range(size):
            groups += 1
            # Model exactly the positive claims that can be witnessed.
            eligible = [v for v in range(size) if v & ~actual == 0]
            pairs += size
            first = min(costs[size - 1 - v] for v in eligible)
            assert first == costs[size - 1 - actual]
            lo, hi, calls = 0, size - 1, 0
            while lo < hi:
                mid = (lo + hi) // 2
                if first <= costs[mid]:
                    hi = mid
                else:
                    lo = mid + 1
                calls += 1
            assert size - 1 - lo == actual and calls <= h
            lookups += calls
    print("groups", groups, "mask pairs", pairs, "threshold comparisons", lookups)


def fields():
    # Confirm the two edge cases of a new threshold field, including m=0.
    cases = 0
    for bound in range(65):
        width = (bound + 1).bit_length()
        for minimum in [None, *range(bound+3)]:
            field = 0 if minimum is None or minimum > bound else 1 + minimum
            assert 0 <= field < 2**width
            for m in range(bound+1):
                assert (field > 0 and field <= m+1) == (minimum is not None and minimum <= m)
                cases += 1
    print("field comparisons", cases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with Python assertions enabled")
    clocks()
    adaptive()
    packed()
    fields()
