"""Finite checks for the relative interval argument. No stage-sized oracle."""
from itertools import combinations
from math import isqrt, prod


def parameters():
    # Compare exponents, never form p or a set of actual stage addresses.
    for q in range(12, 513):
        h, r = 4 * q * q, 1 << q
        assert h + 2 <= r
        assert r + q + 1 < 1 << h
        assert (q + 1) ** 2 < h - 1
        assert sum(r // (1 << e) for e in range(1, q + 1)) <= r
    for r in range(1, 257):
        addresses = []
        for e in range(1, r.bit_length()):
            for d in (1, 2, e, e + 3):
                a = 2 * d + (1 << e)
                for u in range(1, r // a + 1):
                    level = (a * u).bit_length() - 1
                    assert d * u < 1 << level
                    if d == 1:
                        addresses.append((e, u - 1))
        assert len(addresses) <= r


# Sparse raw table, indexed by the integer value of a seven-bit word.
# For an unambiguous witness y the positive branch probes (x,y) and
# requires a negative answer to (x-1,0). If x-1 is added carelessly
# the previous positive branch disappears. Higher levels read the
# lower replies, including negative ones, to select their thresholds.
N = 128
WIDTHS = (1, 3, 3)
PAYLOADS = 64


def trial(raw):
    start, span = N // 2, N // 2
    vector, protected = [], set()
    for width in WIDTHS:
        span //= width + 1
        bits = []
        for t in range(1, width + 1):
            x = N - (start + t * span)
            ok = x in raw and raw.get(x - 1) != 0
            if ok:
                protected.update(((x, raw[x]), (x - 1, 0)))
            bits.append(ok)
        vector.append(tuple(bits))
        start += span * sum(bits)
    # A deterministic target also directly probes a raw address.
    guess = (N - start - 1, 1)
    answer = (sum(vector[-1]) % 2) ^ (raw.get(guess[0]) == guess[1])
    return tuple(vector), answer, protected, {guess}


def rows(keep_paths, keep_target):
    raw = {}
    result = []
    for i in range(N + 1):
        v, ans, paths, target = trial(raw)
        if i >= N // 2:
            assert sorted(raw) == list(range(N - i, N))
            result.append((v, ans, (N - i) % 2))
        if i < N:
            avoid = (paths if keep_paths else set()) | (target if keep_target else set())
            assert len(avoid) < PAYLOADS
            x = N - i - 1
            raw[x] = next(y for y in range(PAYLOADS) if (x, y) not in avoid)
    return result


def audit(table):
    """Count illegal falls, legal resets, and changes with no summary change."""
    bad = resets = drift = 0
    for (v, a, b), (w, c, d) in zip(table, table[1:]):
        assert b != d
        for j, (old, new) in enumerate(zip(v, w)):
            drops = sum(x and not y for x, y in zip(old, new))
            if v[:j] == w[:j]:
                bad += drops
            else:
                resets += drops
        drift += v == w and a != c
    return bad, resets, drift


def chain():
    table = rows(True, True)
    bad, resets, drift = audit(table)
    assert bad == drift == 0 and resets > 0
    runs = 1 + sum(x[0] != y[0] for x, y in zip(table, table[1:]))
    assert runs == prod(w + 1 for w in WIDTHS) < len(table)
    assert any(ans != bit for _, ans, bit in table)
    lost = audit(rows(False, True))[0]
    changed = audit(rows(True, False))[2]
    assert lost > 0 and changed > 0
    print(f"{len(table)} rows, {runs} runs, {resets} legal bit resets")
    print(f"Without path protection: {lost} illegal drops")
    print(f"Without target protection: {changed} changes at identical summaries")


def bits(x):
    return format(x, "b")


def field(w):
    return "1" * len(w) + "0" + w


def width(h):
    return 1 + isqrt(h - 1)


def code(g, b, h, j, z):
    m = width(h)
    header = "1" + field(g) + field(bits(b)) + field(bits(h))
    return int(header + f"{j:0{m}b}{z:0{m}b}" + "0" * (b * j), 2)


def decode(k):
    # Check the numerical syntax only. Treat g as opaque.
    if k <= 0:
        return None
    s = bits(k)[1:]
    fields = []
    for _ in range(3):
        n = s.find("0")
        if n < 0 or len(s) < 2 * n + 1:
            return None
        fields.append(s[n+1:2*n+1])
        s = s[2*n+1:]
    g, bs, hs = fields
    if not bs.startswith("1") or not hs.startswith("1"):
        return None
    b, h = int(bs, 2), int(hs, 2)
    m = width(h)
    if len(s) < 2 * m:
        return None
    j, z = int(s[:m], 2), int(s[m:2*m], 2)
    if j >= m or len(s) != 2 * m + b * j or "1" in s[2*m:]:
        return None
    return g, b, h, j, z


def lengths():
    trials = 0
    for c in (1, 2, 3, 8, 127, 128, 129):
        b = 1 + (c - 1).bit_length()
        for h in range(1, 65):
            m = width(h)
            largest = 0
            for j in range(m):
                for z in range(1 << m):
                    g = "001010"
                    k = code(g, b, h, j, z)
                    assert decode(k) == (g, b, h, j, z)
                    assert h <= k and c * (largest + 1) <= k
                    if j:
                        assert decode(k ^ 1) is None
                    trials += 1
                largest = k  # the last threshold of this position
            assert decode(code("00", b, h, m, 0)) is None
    for k in range(1 << 16):
        data = decode(k)
        if data is not None:
            assert code(*data) == k
    print(f"{trials} length round trips with padding and clock checks")


def recover(h, accepted):
    """Evaluate only the finite truth tables of the threshold test."""
    if h == 0:
        return "" if accepted else None
    m = width(h)
    padded = [w.ljust(m*m, "0") for w in accepted]
    rows_done = []
    for j in range(m):
        # Every earlier answer is used for each row, including absence.
        prev = [next((u for u, yes in enumerate(row) if yes), None)
                for row in rows_done]
        possible = []
        if None not in prev:
            prefix = "".join(f"{u:0{m}b}" for u in prev)
            possible = [int(w[m*j:m*(j+1)], 2) for w in padded
                        if w.startswith(prefix)]
        row = [any(x <= z for x in possible) for z in range(1 << m)]
        rows_done.append(row)
    if not any(rows_done[0]):
        assert all(not any(row) for row in rows_done)
        return None
    answer = "".join(f"{row.index(True):0{m}b}" for row in rows_done)
    return answer[:h]


def interval_first(h, test):
    if not test("1" * h):
        return None
    if not h:
        return ""
    lo, hi = 0, (1 << h) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if test(f"{mid:0{h}b}"):
            hi = mid
        else:
            lo = mid + 1
    return f"{lo:0{h}b}"


def slices():
    total = intervals = 0
    for h in range(8):
        words = [f"{x:0{h}b}" for x in range(1 << h)] if h else [""]
        for size in range(len(words) + 1 if h <= 4 else 3):
            for accepted in combinations(words, size):
                assert recover(h, accepted) == min(accepted, default=None)
                total += 1
        for i in range(len(words) + 1):
            final = set(words[i:])
            first = min(final, default=None)
            assert recover(h, final) == interval_first(h, final.__contains__) == first
            assert all((x in final) == (first is not None and first <= x) for x in words)
            intervals += 1
    print(f"{total} slices, plus {intervals} final intervals")


def compact(g, b, h, j, z):
    ell = h.bit_length() - 1
    a = ell.bit_length()
    m = ell // 4
    header = "1" + field(g) + field(bits(b)) + field(bits(ell))
    return int(header + bits(h) + f"{j:0{a}b}{z:0{m}b}" + "0" * (b * j), 2)


def census_checks():
    code_rows = caps = 0
    for ell in range(4, 257):
        for h in (1 << ell, (2 << ell) - 1):
            for b in (1, 2, 3, 7, 16):
                m, r = ell // 4, ell // (4 * b)
                prev = None
                for j in range(r):
                    lo, hi = (compact("01", b, h, j, z) for z in (0, (1 << m) - 1))
                    assert h <= lo <= hi and hi.bit_length() == lo.bit_length()
                    if prev is not None:
                        assert (prev + 1) << (b - 1) <= lo
                    if ell >= 128:
                        assert hi <= h * h
                    prev = hi
                    code_rows += 1
            for s in (1, 2, 3, 4):
                if ell < 48 * s + 32:
                    continue
                for d in (1, 2, 17, 1024):
                    R = d * (h + 1) ** 2
                    height = 1 + (R.bit_length() - 1) // (8 * s)
                    log_width = ell * ell // s
                    assert 1 <= log_width <= h
                    assert R.bit_length() * height < log_width - 1
                    caps += 1
    print(f"{code_rows} compact row ranges, {caps} restricted chain bounds")

    # Capped count via the least reversed feasible size, then a complete
    # increasing list. Saturation is never used to certify the first word.
    trials = 0
    for size in range(9):
        for accepted in combinations(range(8), size):
            lists = [tuple(combinations(accepted, t)) for t in range(size + 1)]
            for m, r in ((1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (3, 2)):
                M = 1 << (m * r)
                feasible = [M - 1 - t for t in range(min(M, size + 1)) if lists[t]]
                prefix = 0
                for j in range(r):
                    shift = (r - 1 - j) * m
                    z = next(z for z in range(1 << m)
                             if any(x >> (shift + m) == prefix
                                    and (x >> shift) % (1 << m) <= z for x in feasible))
                    prefix = (prefix << m) + z
                count = M - 1 - prefix
                assert count == min(size, M - 1)
                if 0 < count < M - 1:
                    assert lists[count] == (accepted,)
                trials += 1
    print(f"{trials} reversed counts and list checks")


if __name__ == "__main__":
    parameters()
    chain()
    lengths()
    slices()
    census_checks()
