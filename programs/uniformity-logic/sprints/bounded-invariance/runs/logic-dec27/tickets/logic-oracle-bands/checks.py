"""Finite tests for canonical bands. No full oracle is constructed."""
from itertools import combinations, product
from math import isqrt


def scale(h, f):
    assert h >= 1 and f >= 1
    r = min(h - 1, (f - 1).bit_length())
    s = h - 1 - r
    return 1 << r, 1 << s, s


def hit(n, f, present):
    return any(n <= x <= n + n // f for x in present)


def encode(offsets, b):
    # A default is feasible even for an occupied cell.
    return ([b] + list(offsets), [b] + [b - 1 - u for u in offsets])


def tables():
    """All subsets at lengths h and h+1 up through h=3."""
    cases = starts = rectangles = 0
    for h in range(1, 4):
        a = 1 << (h - 1)
        universe = range(a, 4 * a)
        for f in range(1, 2 * a + 2):
            m, b, s = scale(h, f)
            assert m * b == a and b == 1 << s
            for size in range(3 * a + 1):
                for X in combinations(universe, size):
                    points = []
                    for left in range(a, 4 * a, b):
                        offsets = [x - left for x in X if left <= x < left + b]
                        low, high = encode(offsets, b)
                        l, r = min(low), min(high)
                        if l < b:
                            points.extend((left + l, left + b - 1 - r))
                        else:
                            assert not offsets and r == b
                        if h < 3:
                            # All compatible pairs of fixed-width fields.
                            def word(pair):
                                return "".join(format(x, f"0{s + 1}b") for x in pair)
                            assert min(map(word, product(low, high))) == word((l, r))
                            rectangles += 1
                    for n in range(a, 2 * a):
                        assert b <= 1 + n // f and n // f < 4 * b
                        assert hit(n, f, X) == hit(n, f, points)
                        starts += 1
                    cases += 1
    # Equal whole-length extrema do not settle a narrow band.
    assert not hit(10, 4, (8, 15)) and hit(10, 4, (8, 11, 15))
    print(f"{cases} tables, {starts} starts, {rectangles} field products")


def patterns(h, f):
    a = 1 << (h - 1)
    _, b, _ = scale(h, f)
    cells = tuple(range(a, 2 * a, 5 * b))
    starts = tuple(n for left in cells for n in range(left, left + b))
    choices = [(None, *range(left, left + b)) for left in cells]
    vectors = {}
    for pattern in product(*choices):
        X = tuple(x for x in pattern if x is not None)
        answer = tuple(hit(n, f, X) for n in starts)
        assert answer not in vectors
        vectors[answer] = X
        recovered = tuple(max((starts[i] for i in range(j, j + b) if answer[i]),
                              default=None) for j in range(0, len(starts), b))
        assert recovered == pattern
    return starts, vectors


def decode():
    count = 0
    for h in range(1, 7):
        for f in range(1, (1 << h) + 2):
            m, b, s = scale(h, f)
            _, vectors = patterns(h, f)
            assert len(vectors) == (b + 1) ** ((m + 4) // 5)
            assert (1 << (m * (s + 1))) <= len(vectors) ** 10
            count += len(vectors)
    # A word at the next length hides all choices for a doubling band.
    assert all(hit(n, 1, (8,)) for n in range(4, 8))
    # With adjacent occupied cells, point 10 hides the optional point 8.
    assert all(hit(n, 4, (10,)) == hit(n, 4, (8, 10)) for n in range(8, 12))
    print(f"{count} separated patterns and two collision controls")


def adaptive():
    # Two two-point cells, three choices per cell, four trial assignments.
    # The toy target chooses a second direct probe from the first reply.
    starts, vectors = patterns(5, 8)
    assert starts == (16, 17, 26, 27) and len(vectors) == 9
    probes = set()
    pool = range(33)  # 4 starts x 4 assignments x 2 direct probes, plus 1

    def run(summary, positive):
        out = []
        for n in starts:
            first = (n, summary)
            probes.add(first)
            flag = first in positive
            second = (n, 4 + int(flag) + 2 * (summary % 2))
            probes.add(second)
            out.append(flag ^ (second in positive) ^ bool(summary & (1 << (n % 2))))
        return tuple(out)

    old = [run(q, set()) for q in range(4)]
    chosen = next(v for v in vectors if v not in old and vectors[v])
    planted = {(x, next(y for y in pool if (x, y) not in probes)) for x in vectors[chosen]}
    assert planted.isdisjoint(probes)
    # Covers every possible recomputation of the two summary bits.
    for q in range(4):
        assert run(q, planted) == old[q] != chosen
    print("Adaptive trials replayed under all four updated assignments")


def denominators():
    return (lambda h: 1,
            lambda h: h,
            lambda h: h if h & (h - 1) == 0 else 1,
            lambda h: 1 << (2 * h),
            lambda h: h ** 2 + 1)


def packing():
    """Check that simulated greedy loads justify the squared length bound."""
    layouts = fields = 0
    for f, stop in zip(denominators(), (256, 256, 256, 14, 40)):
        loads = [0, 0]
        F = 0
        for h in range(1, stop + 1):
            m, _, s = scale(h, f(h))
            F += m * (s + 1)
            for _ in range(6 * m):
                k = len(loads) - 1
                assert h <= k
                if loads[k] + s + 1 > k:
                    loads.append(0)
                    k += 1
                loads[k] += s + 1
                assert loads[k] <= k
                fields += 1
            assert all(loads[i] + loads[i + 1] > i for i in range(1, k))
            assert sum(loads) == 6 * F
            assert k * (k - 1) <= 24 * F
            layouts += 1
    print(f"{layouts} layout prefixes, {fields} fields")


def budgets():
    tested = 0
    for f in denominators():
        weights = [0]
        F = 0
        for H in range(1, 1025):
            m, _, s = scale(H, f(H))
            weights.append(m * (s + 1))
            F += weights[H]
            assert H <= weights[H] <= 1 << (H - 1)
            assert H * (H + 1) <= 2 * F and F < 1 << H
            R = isqrt(F) // 8
            u = ((2 * F - 1).bit_length() + 1) // 2
            assert (1 << (2 * (u - 1))) < 2 * F <= (1 << (2 * u))
            if H < 256:
                continue
            # Compare exponents and bit lengths, without constructing p.
            assert u <= H and 1 << u <= F
            assert sum(weights[:u]) * 2 < F
            assert R * R + H + R < 2 * F
            assert (2 * F + 2 * H + 1).bit_length() <= R
            rows = weights[u:]
            S = max(sum(rows[::2]), sum(rows[1::2]))
            assert 4 * S >= F and 64 * R * R <= F and 10 * R * R < S
            tested += 1
    print(f"{tested} stage budgets at five denominator schedules")


def indexed():
    """Use downward prefixes at canonical length H for one relation.
    Check the boundary at which the 8h coding first fits, not just h large.
    No full array of 2^H entries is built.
    """
    calls = examples = excluded = 0
    for d in range(4):
        for h in range(1, 10):
            H = 8 * h
            f = H ** d
            a, u = 1 << (H - 1), 1 << h
            m, b, _ = scale(H, f)
            count = h ** d
            if b < u or 5 * (count - 1) >= m:
                excluded += 1
                continue
            # Include both extrema, leading-zero words, and empty sections.
            # A section is determined here by its least value.
            for phase in range(4):
                minima = [([None, 0, u - 1, (7*i + h) % u][(i + phase) % 4])
                          for i in range(count)]
                left = [a + 5*i*b for i in range(count)]
                for i, low in enumerate(minima):
                    end = left[i] + u - 1
                    assert end < 2 * a and end.bit_length() == H
                    for y in range(u):
                        start = end - y
                        stop = start + start // f
                        # Neither a previous section nor a later one is reachable.
                        if i + 1 < count:
                            assert stop < left[i+1]
                        if i:
                            assert left[i-1] + u - 1 < start
                        assert stop < 4 * a
                        if low is None:
                            answer = False
                        else:
                            # Intersection with the prefix through end-low.
                            answer = max(start, left[i]) <= min(stop, end - low)
                        assert answer == (low is not None and low <= y)
                        calls += 1
                    examples += 1
    print(f"{examples} indexed sections, {calls} thresholds, small exceptions = {excluded}")


def indexed_loads():
    """Use truncated toy parameters for consecutive powers."""
    prefixes = 0
    for d in range(3):
        for r in (d, d + 1):
            k = 1
            slot = load = spent = capacity = 0
            for h in range(1, 23):
                m, _, s = scale(h, h ** r)
                for count, width in ((h ** d, h), (6 * m, s + 1)):
                    for _ in range(count):
                        assert k >= h
                        if load + width > k:
                            assert width <= k
                            capacity += k
                            slot += 1
                            if slot == k ** d:
                                k += 1
                                slot = 0
                            load = 0
                        load += width
                        spent += width
                        assert slot < k ** d and load <= k
                assert capacity <= 2 * spent
                assert sum(j ** (d + 1) for j in range(1, k)) <= capacity
                prefixes += 1
    print(f"{prefixes} indexed allocation prefixes")


if __name__ == "__main__":
    tables()
    decode()
    adaptive()
    packing()
    budgets()
    indexed()
    indexed_loads()
