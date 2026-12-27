"""Finite structural tests of the sparse through-acceptance oracle."""

from collections import defaultdict
from itertools import product


def address(k, i):
    assert 1 << i <= k
    return 4 * ((1 << k) + i) + 1


def decode(q):
    """All-ones words only. Raw lengths are multiples of four."""
    if q < 9 or q % 4 != 1:
        return None
    z = q // 4
    k = z.bit_length() - 1
    i = z - (1 << k)
    # Equivalent to 2**i <= k, without an oversize shift.
    return (k, i) if i < k.bit_length() else None


def addresses():
    stop = 1 << 19
    pairs = [(k, i) for k in range(1, 17) for i in range(k.bit_length())]
    expected = {address(k, i): (k, i) for k, i in pairs}
    assert len(expected) == len(pairs)
    assert all(q > 1 << k and q % 4 == 1 for q, (k, _) in expected.items())
    assert {q: decode(q) for q in range(stop) if decode(q) is not None} == expected
    print("address decoder", len(pairs), "canonical lengths below", stop)


def endpoints():
    count = 0
    blocks = 0
    for i, t in product(range(5), [None, *range(259)]):
        first = 1 << (1 << i)
        exceptional = set()
        for n in range(258):
            def by(u):
                return t is not None and t <= u

            if n < first:
                answer = coarse = by(n)
            else:
                k = n.bit_length() - 1
                b = 1 << k
                assert address(k, i) + address(k + 1, i) <= 24 * (n + 1)
                a, z = by(b), by(2 * b)
                if a or n == b:
                    answer = a
                elif not z:
                    answer = False
                else:
                    assert b < t <= 2 * b
                    exceptional.add(b)
                    answer = by(n)
                coarse = a if n == b else z
            assert answer == by(n)
            if n >= 1 and t != 0:
                if t is None or 2 * n <= t:
                    assert not coarse
                elif 2 * t <= n:
                    assert coarse
            count += 1
        assert len(exceptional) <= int(t is not None)
        blocks += len(exceptional)
    print("threshold triples", count, "exceptional blocks", blocks)


def scales():
    # Use logarithms of exact powers of two. Never materialize 2**K.
    for r in range(10, 21):
        log_m = 1 << r
        K = log_m**2
        H = 2 * r + 1
        D = 1 << (H * H)
        m = 1 << log_m
        w = m // (16 * D)
        assert 1 << (H - 1) == K and (K + 1) ** H <= D
        assert m // 4 == 4 * D * w and w > 0
        d = log_m // 2 - 1
        e = log_m
        assert m - e - 2 > log_m + H * H + K
        assert w >= d + 1 and 2 * d * log_m < K
        assert (2 * m - 1) + 2 + m - 4 <= m**2
    print("scale checks", 11)


# A smaller block with exactly four still-variable horizon levels.
# Empty prefix through time M, test all monotone rows of the three
# variable predicates. All other predicates are identically false.
M = 2048
LOW = M.bit_length()
HIGH = LOW + 3
T = 4 * (1 << (HIGH + 1)) - 1
LEVELS = tuple(range(LOW, HIGH + 1))
D = (len(LEVELS) + 1) ** 3
BASE = 0
NESTED_QUERY = address(LOW, 1)
assert (1 << (HIGH - 1)) < NESTED_QUERY + 1 <= (1 << HIGH)


def table(marker, k, i):
    """Local threshold predicates for a single symbolic marker (length,payload)."""
    u = 1 << k
    if i == 0:
        return marker[0] + 1 <= u
    if i == 1:
        return marker[0] % 8 == 0 and marker[0] + 1 <= u
    if i == 2:
        return NESTED_QUERY + 1 <= u and not table(marker, LOW, 1)
    return False


def answers(marker):
    return {(k, i): table(marker, k, i) for i in range(3) for k in LEVELS}


def paths(bits, n, marked=None):
    """Adaptive probe sequence. Charge lengths plus replies, no TM simulation."""
    a = bits[HIGH, 2]
    second = LOW if a else LOW + 1
    b = bits[second, 1]
    third = LOW if b else LOW + 1
    c = bits[third, 0]
    payload = 4 * int(a) + 2 * int(b) + int(c)
    word = (4 * (n // 4), payload)
    direct = word == marked
    cost = address(HIGH, 2) + address(second, 1) + address(third, 0) + word[0] + 4
    assert cost <= T
    return word, (a, second, b, third, c, direct)


def stress():
    # Materialize the paths of all patterns before looking at possible markers.
    tried = defaultdict(set)
    rows = set()
    for cut in product(range(LOW, HIGH + 2), repeat=3):
        bits = {(k, i): k >= cut[i] for i in range(3) for k in LEVELS}
        rows.add(tuple(bits.values()))
        for n in range(M, 2 * M):
            (l, p), _ = paths(bits, n)
            tried[l].add(p)
    assert len(rows) == D
    assert (1 << (M - BASE - 2)) > M * D * T
    classes = defaultdict(list)
    for l in range(M, 2 * M, 4):
        payload = next(p for p in range(16) if p not in tried[l])
        marker = l, payload
        bits = answers(marker)
        key = tuple(bits.values())
        assert key in rows
        assert bits[HIGH, 2] != bits[LOW, 1]
        assert all(not table(marker, k, i) for k in range(1, LOW) for i in range(3))
        classes[key].append(marker)
    assert len(classes) == 2  # the parity predicate can reveal one bit
    group = max(classes.values(), key=len)
    w = M // (16 * D)
    assert len(group) >= 4 * w and w >= 1
    # Exercise a wider interval than the worst-case pigeonhole guarantee.
    w = (len(group) - 1) // 2
    low, mid, high = group[0], group[w], group[2 * w]
    a, t, z = [marker[0] + 1 for marker in (low, mid, high)]
    assert a <= t - w <= t <= t + w < z
    bits = answers(mid)
    for n in range(a, z):
        simulated = paths(bits, n)
        for marker in (low, mid, high):
            assert paths(answers(marker), n, marker) == simulated
        for verdict in (True, False, None):
            if verdict is not None:
                selected = high if verdict else low
                assert verdict != (selected[0] + 1 <= n)
            elif t - w <= n <= t + w:
                assert M <= n < 2 * M
    assert a <= t - 1 < t < z
    print("adaptive simulations", M * D, "worlds", M // 4,
          "class sizes", sorted(map(len, classes.values())),
          "forced interval", (t - w, t + w))


def initialize(data):
    """Finite model of the blank initializer. Each dispatch state stores one destination."""
    width = max(1, (len(data).bit_length() - 1) // 2)
    targets = [data[j:j + width].ljust(width, "0") for j in range(0, len(data), width)]
    # Every entry is a transition (output bit, suffix destination).
    printer = {"".join(bits): (bits[0], "".join(bits[1:]))
               for r in range(1, width + 1) for bits in product("01", repeat=r)}
    counter = []
    output = []
    scans = 0
    while True:
        state = 0
        for mark in counter:
            assert mark == 1
            state += 1
            scans += 1
        if state == len(targets):
            break
        dest = targets[state]
        counter.append(1)
        while dest:
            bit, dest = printer[dest]
            output.append(bit)
    assert 2 * scans == len(targets) * (len(targets) + 1)
    assert len(printer) + 2 == 2 ** (width + 1)
    return "".join(output)


def auxiliary():
    def frame(x):
        return "1" * len(x) + "0" + x

    def read_field(x):
        n = x.index("0")
        return x[n + 1:2 * n + 1], x[2 * n + 1:]

    tests = 0
    lengths = set()
    for width in [0, 1, 3, 7, 12, 16, 31, 32, 63, 127, 256, 511]:
        code = ("01000111" * (width + 1))[:width]
        for n in [0, 1, 2, 3, 30, 31, 32, 33, 2**40 - 1, 2**40, 2**127 + 3]:
            data = frame(code) + frame(format(n, "b"))
            bits = initialize(data)
            parsed, suffix = read_field(bits)
            horizon, rest = read_field(suffix)
            assert parsed == code and int(horizon, 2) == n
            assert rest == "0" * len(rest)
            lengths.add(max(1, (len(data).bit_length() - 1) // 2))
            tests += 1
    print("framed initializers", tests, "block widths", sorted(lengths))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    addresses()
    endpoints()
    scales()
    stress()
    auxiliary()
