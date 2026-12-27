"""Deterministic finite tests for the ORACLE packing ticket. Python 3.10+."""
from collections import defaultdict
from itertools import combinations

INF = float("inf")


def correction():
    coeff = [1]
    count = 0
    for degree in range(1, 145):
        coeff = [3, coeff[0] + 2, *coeff[1:]]
        assert coeff == [3] + [5] * (degree - 1) + [3]
        for x in range(6, 38):
            now = after = 1
            for _ in range(degree):
                now = 3 + 2 * x + x * now
                after = 3 + 2 * (x + 1) + (x + 1) * after
            assert now + 3 <= 4 * x**degree
            assert 7 + 2 * (x - 6) + now <= 6 * x**degree
            assert after - now >= 3 * degree * x ** (degree - 1)
            count += 1
    print("delay recurrence, upper and leading-term gap", count)


def wait_trace(v, width):
    # None is blank. Cells 1,...,width are the little-endian digits.
    assert 0 <= v < 2**width
    tape = [None] + [(v >> j) & 1 for j in range(width)] + [None]
    head, ticks, returning = 1, 0, False
    while True:
        ticks += 1
        old = tape[head]
        if returning:
            if old is None:
                assert head == 0
                head, returning = 1, False
            else:
                head -= 1
        elif old == 0:
            tape[head] = 1
            head += 1
        elif old == 1:
            tape[head] = 0
            head -= 1
            returning = True
        else:
            assert head == width + 1
            return ticks


def timing():
    traces = 0
    for width in range(12):
        for v in range(1 << width):
            ticks = wait_trace(v, width)
            assert ticks == 4 * v - 2 * v.bit_count() + width + 1
            for H in range(4 * v, 4 * v + 4):
                assert abs(ticks - H) <= width + 3
            traces += 1

    def left(i):
        return 3 * i**2 + 20 * i + 11

    def right(i):
        return left(i) + 2 * (i % 9)

    tests = 0
    for b in range(6):
        def idx(t):
            return (t + 2) ** (b + 3)

        for C in range(6):
            for n in range(2 * C, 20):
                j = (idx(n) + idx(n + 1)) // 2
                for t in range(25):
                    h = right(idx(t))
                    err = C * (t + 2)**b
                    if t <= n:
                        assert h + err < left(j)
                    else:
                        assert h - err > right(j)
                    tests += 1
    print("countdown traces and charged band tests", traces, tests)


def parallel_control():
    previous = None
    for t in range(1 << 16):
        r = (t+1).bit_length() - 1
        k = 4*r + 32
        y = 1 << k
        w = 1 << (k//2)
        start = (y + w if (k//4) % 2 == 0 else 2*y - 2*w)
        D = w // (2 << r)
        assert D == 1 << (r+15)
        H = start + (t + 1 - (1 << r))*D
        Q = H + D//2
        x = t + 6
        cost = 1
        for _ in range(4):
            cost = 3 + 2*x + x*cost
        elapsed = 7 + 2*t + cost
        assert 3*y <= cost * 2**32 and 2*elapsed < y
        assert start <= H < Q < start+w and H - elapsed > 0
        v = (H - elapsed)//4
        width = H.bit_length()
        end = elapsed + 4*v - 2*v.bit_count() + width + 1
        assert abs(end-H) <= width+3
        assert end < Q
        if previous:
            q0, d0 = previous
            assert q0 < end and q0 + d0//2 <= H
        previous = Q, D
    print("parallel control slots, including block changes", 1 << 16)


def translate_cover():
    # Every nonempty subset of the three-dimensional cube.
    cube = set(range(8))
    count = 0
    for mask in range(1, 256):
        event = {u for u in cube if mask >> u & 1}
        shifts = [{u ^ d for u in event} for d in cube]
        p = (8 + len(event) - 1) // len(event)
        missing = cube.copy()
        for _ in range(4):
            before = len(missing)
            for _ in range(p):
                old = len(missing)
                assert sum(len(missing & a) for a in shifts) == old * len(event)
                missing -= max(shifts, key=lambda a: len(missing & a))
                assert old + p * len(missing) <= p * old
            assert 2 * len(missing) <= before
        assert not missing
        # Repetition allows two equal translations, including the full cube.
        pairs = combinations(shifts + [shifts[0]], 2)
        if any(a | b == cube for a, b in pairs):
            assert 2 * len(event) >= len(cube)
        count += 1
    print("translation and greedy halving tests", count)


def block(k):
    return 1 << k, 1 << (k // 2)


def choose(k):
    # Use the actual selection inequality with a finite test menu in place
    # of the enumerator. Several maps deliberately target the first bin.
    y, w = block(k)
    B, programs = y // w, 1 << (k // 8)
    rows = []
    for r in range(k + 1):
        m = 1 << r
        hits = [0] * B
        for t in range(m, 2*m):
            for i in range(programs):
                z = (t if i == 0 else t*t if i == 1 else y + w + t % w)
                if y <= z < 2*y:
                    hits[(z-y)//w] += 1
        assert sum(hits) <= programs * m
        high = {j for j, h in enumerate(hits) if B*h > 4*(k+1)*programs*m}
        assert 4 * (k+1) * len(high) <= B
        rows.append(high)
    first = min(set(range(1, B-1)).difference(*rows))
    return range(y + first*w, y + (first+1)*w)


def next_power(y):
    return 1 << (y-1).bit_length()


def check_contract():
    k0 = 6
    m = 1 << k0
    cap = m**2
    bins = [choose(k) for k in range(k0, cap.bit_length()+1)]
    # A larger case exercises actual exclusion by concentrated reports.
    big, width = block(16)
    assert choose(16).start >= big + 2*width
    for k, points in enumerate(bins, k0):
        y, w = block(k)
        assert len(points) == w and w**3 >= y and y < points.start < points.stop < 2*y
    selected = {y for points in bins for y in points}
    numeric = sorted(selected)
    for n in range((len(numeric) - 1)//2):
        assert numeric[2*n] < numeric[2*n+1] < numeric[2*n+2]

    def clocks(t):
        return (t, t+2, 2*t+3, 16*t+2, t*t, INF)

    def reply(v, y):
        short = y + 1
        slow = y > 0 and y not in selected and v <= next_power(y)
        if slow:
            assert 0 <= v <= 2*y
        # Only the capped record is visible. Truncate a huge extra delay.
        cost = short + ((1 << min(y, cap.bit_length())) if slow else 0)
        if cost > cap:
            return None
        return cost, v <= y

    # Delaying exactly up to 2*y would reveal this adjacent pair's cut.
    # Rounding down to the specified power threshold hides it here.
    y = 41
    assert y not in selected and next_power(y) < 2*y
    assert reply(2*y, y) == reply(2*y+1, y) == (y+1, False)
    thresholds = sorted({next_power(y) for y in range(1, cap+1)} |
                        {points.stop-1 for points in bins})
    groups = defaultdict(list)
    for t in range(m, 2*m):
        times = clocks(t)
        if any(v in selected for v in times):
            continue
        rank = tuple(sum(v <= y for y in thresholds) for v in times)
        groups[rank].append(t)
    checks = cuts = 0
    for group in groups.values():
        times = clocks(group[0])
        for t in group[1:]:
            for a, b in zip(times, clocks(t)):
                for y in range(cap+1):
                    assert reply(a, y) == reply(b, y)
                    checks += 1
        cuts += sum(b == a + 1 for a, b in zip(group, group[1:]))
    assert cuts and checks and sum(map(len, groups.values())) < m
    print("small menu, equal full-array entries and adjacent ambiguous cuts", checks, cuts)


def address(k, i, z):
    return 4 * (2**(2*k) + i * 2**k + z - 2**k) + 1


def decode(q):
    assert q % 4 == 1
    w = (q - 1) // 4
    top = w.bit_length() - 1
    assert top % 2 == 0
    k = top // 2
    i, offset = divmod(w - (1 << top), 1 << k)
    return k, i, (1 << k) + offset


def summaries():
    # Use small blocks and fixed interior bins to exercise address and
    # inspector invariants independently of the asymptotic selection test.
    def chosen(k):
        y, w = block(k)
        return range(y + 2*w, y + 3*w)

    def stored(q):
        k, i, z = decode(q)
        return 2**i <= k and (z == 1 << k or z in chosen(k))

    addresses = set()
    for k in range(5, 12):
        y = 1 << k
        for i in range(k.bit_length()):
            for z in range(y, 2*y):
                q = address(k, i, z)
                assert decode(q) == (k, i, z) and q not in addresses
                assert 4*y*y < q < 8*y*y and 2*y < q
                addresses.add(q)

    checks = fallback = 0
    for k in range(5, 10):
        y = 1 << k
        for n in range(y, 2*y):
            # The dummy source accepts at zero. Probe its row for availability.
            here = stored(address(k, 0, n))
            assert here == (n in chosen(k) or n == y)
            q = address(k, 1, n) if here else address(k+1, 1, 2*y)
            assert stored(q) and q <= 32*n*n
            horizon = decode(q)[2]
            for t in (0, n-1, n, n+1, 2*y, 2*y+1, 2*n, 2*n+1, INF):
                hit = t <= horizon
                search = not here and hit
                if search:
                    radius = 0 if n in chosen(k) else n
                    assert t != INF and abs(t-n) <= radius
                    fallback += 1
                answer = (t <= n) if search else hit
                assert answer == (t <= n)
                checks += 1
    assert fallback
    print("distinct formula addresses, exact inspector cases, slow fallbacks",
          len(addresses), checks, fallback)


def transcripts():
    # Scaled single-marker model. Test all tables and candidate bounds for
    # an adaptive probe that switches between summaries and raw words.
    m = 128
    words = [(l, p) for l in range(m, 2*m, 4) for p in range(64)]
    horizons = (m, m+40, m+41, m+42, m+43, 2*m)
    good = [(l, p) for l, p in words if not m+40 <= l+1 <= m+43]

    def table(l):
        return tuple(l+1 <= z for z in horizons)

    def inspect(n, row, marker):
        state, path, seen = n, [], set()
        for i in range(9):
            if i % 3 != 1:
                j = (state + i) % len(row)
                bit = row[j]
            else:
                j = (m + 4*(state % (m//4)), (state // 7 + i) % 64)
                bit = j == marker
                seen.add(j)
            state = (5*state + 3*bit + 37*i) % 3137
            path.append((j, bit))
        return path, seen

    tables = {table(l) for l, _ in good}
    assert len(tables) == 2
    reserved = set()
    paths = {}
    for row in tables:
        for n in range(m, 2*m):
            path, seen = inspect(n, row, None)
            reserved.update(seen)
            paths[row, n] = path
    trials = 0
    lengths = defaultdict(set)
    for x in good:
        if x in reserved:
            continue
        row = table(x[0])
        lengths[row].add(x[0])
        for n in range(m, 2*m):
            assert inspect(n, row, x)[0] == paths[row, n]
            trials += 1
    for group in lengths.values():
        ts = [l+1 for l in sorted(group)]
        w = (len(ts)-1)//2
        assert w >= 1 and ts[0] <= ts[w]-w <= ts[w]+w < ts[2*w]
    assert trials and reserved
    print("adaptive comparisons, reserved raw words, surviving lengths",
          trials, len(reserved), sorted(map(len, lengths.values())))


if __name__ == "__main__":
    correction()
    timing()
    parallel_control()
    translate_cover()
    check_contract()
    summaries()
    transcripts()
