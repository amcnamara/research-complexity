"""Finite tests for the inclusive interval reductions. Only integer arithmetic."""
from bisect import bisect_left
from itertools import combinations
from random import Random


def end(v, d):
    assert v > 0 and d > 0
    return v + v // (v.bit_length() ** d)


def image(j, c, degree):
    ticks = 2 * j + 3 + (j + 2) ** degree
    return 2 * c * (ticks + 1) ** 2


def code(n, d, i, z):
    return ((n ** d + i) << (8 * n)) + z


def first_from_prefix(w, reply):
    if not reply(0):
        return None
    lo, hi = 0, w
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if reply(mid):
            lo = mid
        else:
            hi = mid
    return w - 1 - lo


def experiments(n, d, c, degree, masks):
    """Check the direct scan and the individually recompiled prefix test."""
    w, m = 1 << n, n ** d
    starts = [[image(code(n, d, i, z), c, degree) for z in range(w)] for i in range(m)]
    bands = {v: end(v, d) for row in starts for v in row}
    # Add the very first offset of the next length and the last of the preceding.
    guards = [image(code(n + 1, d, 0, 0), c, degree)]
    if n > 1:
        guards.append(image(code(n - 1, d, (n - 1) ** d - 1, w // 2 - 1), c, degree))
    rows = scans = calls = 0
    for mask in masks:
        words = [[u for u in range(w) if mask >> (i * w + u) & 1] for i in range(m)]
        direct = sorted(guards + [row[w - 1 - u] for row, xs in zip(starts, words) for u in xs])
        prefix = sorted(guards + [row[z] for row, xs in zip(starts, words)
                                  for z in range(w) if any(u <= w - 1 - z for u in xs)])
        for row, xs in zip(starts, words):
            rows += 1
            expect = min(xs, default=None)
            positive = []
            for z, v in enumerate(row):
                scans += 1
                if direct[bisect_left(direct, v)] <= bands[v]:
                    positive.append(z)
            assert (w - 1 - max(positive) if positive else None) == expect

            def reply(z):
                nonlocal calls
                calls += 1
                v = row[z]
                return prefix[bisect_left(prefix, v)] <= bands[v]

            before = calls
            assert first_from_prefix(w, reply) == expect
            assert calls - before <= n + 1
    return rows, scans, calls


def scan_checks():
    counts = (0, 0, 0)
    rng = Random(781)
    for n, d in [(1, 1), (2, 1), (2, 2), (3, 1), (4, 2), (5, 3)]:
        size = (1 << n) * n ** d
        if size <= 16:
            masks = range(1 << size)
        else:
            masks = [0, 1, 1 << (size - 1), (1 << size) - 1]
            masks.extend(rng.getrandbits(size) for _ in range(24))
        for c, degree in [(1, 1), (275, 7)]:
            counts = tuple(a + b for a, b in zip(counts, experiments(n, d, c, degree, masks)))
    print("Sections, scan replies, prefix calls", counts)


def margins():
    count = 0
    for d in (1, 2, 3, 9, 47):
        for n in (1, 2, 3, 8, 19, 32, 101):
            m = n ** d
            for i in sorted({0, m // 2, m - 1}):
                for z in (0, (1 << n) - 1):
                    j = code(n, d, i, z)
                    k = code(n, d, i + 1, 0)
                    assert k <= code(n + 1, d, 0, 0)
                    for c, degree in [(1, 1), (2, 99), (275, 7), (2 ** 90 + 1, 13)]:
                        v = image(j, c, degree)
                        assert (k - j) * v.bit_length() ** d > j + 2
                        assert end(v, d) < image(k, c, degree)
                        count += 1
    j = code(2, 1, 0, 3)
    v = image(j, 1, 1)
    assert (j, v, end(v, 1), image(j + 1, 1, 1)) == (
        131075, 309261238722, 317191014073, 309265957512)
    assert v < image(j + 1, 1, 1) <= end(v, 1) < image(code(2, 1, 1, 0), 1, 1)
    print("Boundary cases", count, "and adjacent-section leakage reproduced")

def split(k):
    power = (k & -k).bit_length() - 1
    odd = k >> power
    return power - 2, (odd - 1) // 2


def first_fields(k, d, spectra):
    """Simulate the answer list sparsely. Each key with no entry denotes absence."""
    e, h = split(k)
    if e not in spectra or h < 1:
        return {}
    a, m = 1 << (h - 1), h ** d
    b = (a + m - 1) // m
    cells = (3 * a + b - 1) // b
    assert 2 * cells <= 6 * m <= k ** d
    fields = {}
    for v in spectra[e]:
        if a <= v < 4 * a:
            t, u = divmod(v - a, b)
            for index, data in ((2 * t, u), (2 * t + 1, b - 1 - u)):
                assert index < 2 * cells and data.bit_length() <= k
                fields[index] = min(data, fields.get(index, data))
    return fields


def extract(e, h, d, spectra):
    k = (2 * h + 1) << (e + 2)
    fields = first_fields(k, d, spectra)
    a = 1 << (h - 1)
    b = -(-a // h ** d)
    sizes = set()
    for t, data in fields.items():
        u = b - 1 - data if t % 2 else data
        v = a + (t // 2) * b + u
        assert v < 4 * a and v in spectra[e]
        sizes.add(v)
    return sizes


def two_starts(h, d, N):
    a = 1 << (h - 1)
    m = h ** d
    b = (a - 1) // m + 1
    t = (N - a) // b
    q, r = a + (t + 1) * b, end(N, d)
    assert 0 <= t < m and N < q <= r + 1
    yield 2 * t, q - 1 - N
    if q <= r:
        yield 2 * t + 1, r - q


def two_replies(k, d, asks, spectra):
    e, h = split(k)
    m, a = h ** d, 1 << (h - 1)
    b = (a + m - 1) // m
    result = []
    for i, y in asks:
        assert i < k ** d and y < 1 << k
        q = a + (i // 2 + 1) * b
        limit = 2 * b if i % 2 else b
        assert 0 <= y < limit
        values = range(q, q + y + 1) if i % 2 else range(q - 1, q - 2 - y, -1)
        result.append(any(a <= v < 4 * a and v in spectra[e] for v in values))
    assert 1 <= len(result) <= 2
    return any(result)


def field_checks():
    checks = crossing = zero_radius = short_cell = 0
    rng = Random(9931)
    for h in range(1, 12):
        a = 1 << (h - 1)
        full = set(range(a, 4 * a))
        if h <= 3:
            samples = ({v for v in full if mask >> (v - a) & 1} for mask in range(1 << (3 * a)))
        else:
            samples = [set(), full, {a, 2 * a - 1, 2 * a, 4 * a - 1}, {2 * a}]
            samples += [{v for v in full if rng.randrange(7) == 0} for _ in range(4)]
        for sample in samples:
            spectra = {1: sample | {a - 1, 4 * a}, 2: full - sample}
            for e in spectra:
                for d in (1, 2, 5):
                    sizes = extract(e, h, d, spectra)
                    b = -(-a // h ** d)
                    short_cell += int(3 * a % b != 0)
                    for N in range(a, 2 * a):
                        right = end(N, d)
                        assert right - N + 1 >= b and right < 4 * a
                        target = any(v in spectra[e] for v in range(N, right + 1))
                        assert any(N <= v <= right for v in sizes) == target
                        k = (2 * h + 1) << (e + 2)
                        asks = list(two_starts(h, d, N))
                        assert two_replies(k, d, asks, spectra) == target
                        checks += 1
                        crossing += int(right >= 2 * a)
                        zero_radius += int(right == N)
    assert crossing and zero_radius and short_cell
    assert not first_fields(8, 1, {1: {4}})
    assert not first_fields(40, 1, {2: {4}})
    print("Band checks, crossings, zero radii, truncated partitions",
          (checks, crossing, zero_radius, short_cell))


def composed_starts():
    """Use real padded word widths and image arithmetic on small artificial spectra."""
    queries = 0
    spectra = {1: {1, 4, 9, 13, 26}, 2: {2, 8, 10, 16, 23, 31}}
    for N in range(1, 32):
        h = N.bit_length()
        a = 1 << (h - 1)
        for d in (1, 2, 4):
            m = h ** d
            b = (a + m - 1) // m
            for e, spectrum in spectra.items():
                k = (2 * h + 1) << (e + 2)
                answers = []
                for i, y in two_starts(h, d, N):
                    q = a + (i // 2 + 1) * b
                    vals = [v - q if i % 2 else q - v - 1
                            for v in spectrum if a <= v < 4 * a]
                    distances = [x for x in vals if 0 <= x < (2 * b if i % 2 else b)]
                    w = 1 << k
                    assert i + 1 < k ** d and 0 <= y < w
                    j = code(k, d, i, w - 1 - y)
                    for c, degree in ((1, 1), (9, 4)):
                        v = image(j, c, degree)
                        # Only the prefix endpoint is needed to locate the first
                        # possible success at or after j. Add a hostile next section.
                        following = image(code(k, d, i + 1, 0), c, degree)
                        if distances:
                            last = code(k, d, i, w - 1 - min(distances))
                            if j <= last:
                                following = v
                        answers.append(following <= end(v, d))
                        assert answers[-1] == any(u <= y for u in distances)
                        queries += 1
                assert any(answers) == any(N <= v <= end(N, d) for v in spectrum)
    print("Composed threshold queries with padded lengths", queries)


def isolated_point():
    """For the sentence saying the marked point is isolated, enumerate one graph at a time."""
    sizes = set()
    for v in range(1, 6):
        edges = list(combinations(range(v), 2))
        for mask in range(1 << len(edges)):
            degrees = [0] * v
            for bit, (x, y) in enumerate(edges):
                if mask >> bit & 1:
                    degrees[x] += 1
                    degrees[y] += 1
            if max(degrees) <= 3 and 2 * degrees.count(0) == v:
                sizes.add(v)
    assert sizes == {4}
    # A two-vertex graph with exactly one isolated point is impossible.
    # The band at three reaches four on its closed right endpoint.
    for N, expected in [(1, False), (2, False), (3, True)]:
        sizes_seen = extract(3, N.bit_length(), 1, {3: sizes})
        assert any(N <= v <= end(N, 1) for v in sizes_seen) == expected
    print("Isolated marked point through size five", sorted(sizes))


if __name__ == "__main__":
    margins()
    scan_checks()
    field_checks()
    composed_starts()
    isolated_point()
