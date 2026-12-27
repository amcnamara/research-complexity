"""Finite controls for tape-online. Run with plain Python 3.12 or newer.

This models the tape layout at the ends of passes, not a transition compiler.
Indices are available to the tests, not additional work-machine registers.
"""

from itertools import accumulate, combinations_with_replacement, product


def words(n):
    return product((0, 1), repeat=n)


def kernel(m):
    return tuple(int(d.bit_count() == 1) for d in reversed(range(m)))


def direct(pattern, x):
    """Shift an actual zero-filled window. Pattern is oldest first."""
    window = [0] * len(pattern)
    out = []
    for bit in x:
        window.pop(0)
        window.append(bit)
        out.append(sum(a * b for a, b in zip(pattern, window)) % 2)
    return tuple(out)


def check_summary():
    cases = 0
    # The columns u,v specify every linear map on two bits.
    maps = [(0, u, v, u ^ v) for u, v in product(range(4), repeat=2)]
    for n in range(1, 7):
        for f in words(n):
            for x in words(n):
                y = direct(f, x)
                for A, b in product(maps, range(4)):
                    state = acc = weight = 0
                    for bit in y:
                        state = A[state] ^ (b * bit)
                    for tap, bit in zip(reversed(f), reversed(x)):
                        weight = A[weight] ^ (b * tap)
                        acc ^= bit * weight
                    assert state == acc
                    cases += 1

    zero = (0,) * 16
    left = (1,) + zero[1:]
    other = left[:14] + (1, 0)
    a, b, c = (direct(kernel(16), x) for x in (zero, left, other))
    assert a[4] != b[4] and sum(a) % 2 == sum(b) % 2
    assert b[:-1] == c[:-1] and b[-1] != c[-1]
    print(f"{cases} linear summaries, collision and continuation pair checked")


def parse(pattern):
    """Odd active lags are removed in each pass. Return the tap count."""
    if len(pattern) < 2 or pattern[-1]:
        return None
    active = pattern[-2::-1]
    r = 0
    while active:
        if not active[0] or any(active[2::2]):
            return None
        active = active[1::2]
        r += 1
    return r


def select(r, x, d):
    """Replay field swaps and single-bit operations after the offset is read."""
    if not 0 <= d < len(x):
        return None
    code = list(map(int, bin(r)[2:]))
    # Negative symbols are the two marked data bits. The counter is little-endian.
    tape = code[::-1] + list(x)
    pos = len(tape) - 1 - d
    tape[pos] = -1 - tape[pos]
    lo, hi = 0, len(code)
    while True:
        bit = tape[hi]
        for j in range(hi, lo, -1):
            tape[j] = tape[j - 1]
        tape[lo] = bit if bit >= 0 else -1 - bit
        lo += 1
        hi += 1
        if bit < 0:
            break
    assert tape[:lo] == list(x[:len(x) - d])
    assert tape[lo:hi] == code[::-1]

    # Expand by binary decrement. Ignore discarded data on the right.
    field = tape[lo:hi]
    lag = []
    while any(field):
        j = 0
        while field[j] == 0:
            field[j] = 1
            j += 1
        field[j] = 0
        lag.append(0)
    assert len(lag) == r
    tape = tape[:lo] + lag
    answer = 0
    while lo:
        bit = tape[lo - 1]
        if sum(tape[lo:lo + r]) == 1:
            answer ^= bit
        carry = 1
        # Increment little-endian and shift left over the cell just read.
        for j in range(lo, lo + r):
            tape[j - 1], carry = tape[j] ^ carry, tape[j] & carry
        lo -= 1
        if carry:
            break
    return answer


def check_selector():
    for m in range(11):
        for f in words(m):
            assert (parse(f) is not None) == (m >= 2 and f == kernel(m))
    for m in range(2, 1026):
        assert parse(kernel(m)) == (m - 1).bit_length()
    count = 0
    for m in range(2, 11):
        f = kernel(m)
        for n in range(1, 9):
            rows = set()
            for x in words(n):
                y = direct(f, x)
                rows.add(y)
                assert (not any(y)) == (not any(x[:-1]))
                assert select(parse(f), x, n) is None
                for i in range(n):
                    assert select(parse(f), x, n - 1 - i) == y[i]
                    count += 1
            assert len(rows) == 2 ** (n - 1)
            # Views of the logging implementation have fixed control/head and
            # a blank at the head. Radius t reveals just the last t bits.
            labels = {x: direct(f, x)[-1] for x in words(n)}
            first = {}
            for t in range(n + 1):
                possibilities = {}
                for x, bit in labels.items():
                    possibilities.setdefault(x[n-t:], set()).add(bit)
                for x in labels:
                    if len(possibilities[x[n-t:]]) == 1:
                        first.setdefault(x, t)
            a = min(n - 1, m - 1)
            radius = 0 if a == 0 else 1 + (1 << (a.bit_length() - 1))
            assert len(first) == len(labels) and set(first.values()) == {radius}
    print(f"{count} late selections checked, including non-dyadic patterns")
    print("Header checks, row counts, sparse control and local radii passed")


def check_tree():
    for p in range(1, 15):
        m = 1 << p
        scales = [1 << j for j in range(p)]
        assert sum(m // (2 * h) * (h * h // m) for h in scales) < m / 2
        deficit = 0
        for i in range(m):
            # This adversary picks the worst prefix separately at each leaf.
            deficit += max(k - 4 * (i >> (p - k)).bit_count() for k in range(p + 1))
        assert deficit <= 6 * m
        if p <= 8:
            # Reconstruct the cross-matrix from impulses, independent of
            # the analytic formula for its entries.
            for h in scales:
                for j in range(h):
                    x = (0,) * j + (1,) + (0,) * (2 * h - j - 1)
                    col = direct(kernel(m), x)[h:]
                    assert col[j] == 1 and not any(col[j + 1:])
    print("Adaptive prefix and extra cell sums through p=14, impulse tests through p=8")


def check_probes():
    # Eight data slots with ten transitions, including two input pauses.
    cuts = [0, 1, 2, 4, 5, 6, 8, 9, 10]
    walks = 0
    for moves in product((-1, 0, 1), repeat=cuts[-1]):
        positions = list(accumulate(moves, initial=0))
        paid = set()
        for h in (1, 2, 4):
            for i in range(0, 8, 2 * h):
                a, b, end = cuts[i], cuts[i+h], cuts[i+2*h]
                u, v = set(positions[a:b]), set(positions[b:end])
                r = h * h // 8
                patch = u.intersection(range(min(v) - r - 1, max(v) + r + 2))
                assert len(patch) <= len(u & v) + 2 * (r + 1)
                for slot in range(i+h, i+2*h):
                    post = positions[cuts[slot+1]]
                    assert u.intersection(range(post - r, post + r + 1)) <= patch
                for cell in u & v:
                    probe = positions.index(cell, b, end)
                    assert probe not in paid
                    paid.add(probe)
        walks += 1
    print(f"{walks} walks checked for unique charges and post-advance coverage")


def check_lag():
    count = 0
    for times in combinations_with_replacement(range(8), 8):
        if any(t < i for i, t in enumerate(times)):
            continue
        lag = sum(t - i for i, t in enumerate(times))
        for h in (2, 4):
            missing = 0
            for begin in range(h, 8, 2 * h):
                end = begin + h
                emitted = [i for i, t in enumerate(times) if begin <= t < end]
                r = sum(times[i] < end for i in range(begin, end))
                assert emitted[len(emitted)-r:] == list(range(begin, begin + r))
                missing += max(0, h // 2 - r)
            assert missing * h <= 2 * lag
        count += 1
    print(f"{count} ordered emission schedules on eight arrivals checked")


def check_intervals():
    # Exponentiate the logarithm inequalities to compare integers exactly.
    for q in range(1, 9):
        for l, r in product(range(1, 33), repeat=2):
            credit = min(l, q * r)
            left = ((l+r)**(l+r))**q * q**(q * credit)
            right = (l**l * r**r)**q * (q+1)**((q+1) * credit)
            assert left >= right
            assert (left == right) == (l == q * r)

        for n in range(2, 65):
            outputs = [0] * (n * q)
            splits = []
            work = [(0, n)]
            while work:
                a, b = work.pop()
                r = (b-a) // (q+1)
                if r:
                    mid = b-r
                    splits.append((a, mid, b))
                    for j in range(q * r):
                        outputs[q * mid + j] ^= 1 << (a + j)
                    work.extend([(a, mid), (mid, b)])

            pairs = set()
            total = 0
            for a, mid, b in splits:
                for pair in product(range(a, mid), range(mid, b)):
                    assert pair not in pairs
                    pairs.add(pair)
                mask = (1 << mid) - (1 << a)
                for j, row in enumerate(outputs[q * mid:q * b]):
                    assert row & mask == 1 << (a + j)
                total += q * (b-mid)
            # total <= Phi(n) <= total + 2*n*q
            def at_least(t):
                return (q+1)**((q+1)*t) >= n**(n*q) * q**(q*t)

            assert (q+1)**((q+1)*total) <= n**(n*q) * q**(q*total)
            assert at_least(total + 2*n*q)
            if q == 1 and n.bit_count() == 1:
                assert at_least(total)
    print("Exact adjacent increments, pair multiplicity and causal XOR constructions checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    check_summary()
    check_selector()
    check_tree()
    check_probes()
    check_lag()
    check_intervals()
