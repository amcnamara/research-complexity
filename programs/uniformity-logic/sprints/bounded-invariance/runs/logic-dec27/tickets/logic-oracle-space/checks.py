"""Finite arithmetic and transcript checks for the space oracle. No machine search."""
from math import isqrt


def ell(t):
    return (t + 1).bit_length()


def root(m):
    return isqrt(m - 1) + 1 if m else 0


def threshold(s, c):
    return root((s + c - 1) // c)


def address(bits, c, n):
    """Return dependency radius, length without dependency padding, full length."""
    b = min(n + 1, c * ell(n) ** 2)
    fields = (bits, c.bit_length(), max(1, n.bit_length()))
    header = 1 + sum(2 * width + 1 for width in fields)
    other = max(n + 2, c, 1 << bits, header)
    return b, other, max(other, 1 << root(b))


def check_addresses():
    # Prefix testing rejects the late run. Testing at n accepts the early run.
    assert ell(0) == 1
    assert ell(26) ** 2 == 25 < 27 <= 36 == ell(31) ** 2
    count = 0
    for n in range(2048):
        assert 2 ** (ell(n) - 1) < n + 2 <= 2 ** ell(n)
        for c in (1, 2, 3, 4, 7, 9, 16, 31, n + 1, 2 ** 100):
            for bits in (1, 8, 27):
                b, _, length = address(bits, c, n)
                assert b < length
                assert b <= (length.bit_length() - 1) ** 2
                assert (root(b) - 1) ** 2 < b <= root(b) ** 2
                assert c < n + 1 or b == n + 1
                count += 1
    # Extreme coefficient c=n+1. Removing just the last padding term lets
    # these addresses in strictly below the raw length's time threshold.
    for k in range(12, 129):
        m = (k - 1) ** 2 + 1
        b, other, full = address(8, m + 2, m + 1)
        assert b == m + 2
        assert other < 2 ** root(m) == full
    print(f"{count} address bounds, 117 padding omissions, actual-time boundary")


def check_chains():
    # Overapproximate arbitrary adaptive summaries by the union of all
    # reachable raw lengths, allowing every radius satisfying both guards.
    # Bit d means raw length d. cumulative[L] includes summaries through L.
    cumulative = [0]
    for length in range(1, 8193):
        b = min(length - 1, (length.bit_length() - 1) ** 2)
        direct = (1 << (b + 1)) - 1
        nested = cumulative[b]
        assert nested & ~direct == 0
        cumulative.append(cumulative[-1] | direct | nested)
    exceptions = []
    for m in range(1, 170):
        limit = 1 << root(m)
        assert cumulative[limit - 1] >> m == 0
        # Below the first active stage the strict length guard can dominate.
        first = max(m + 1, limit)
        if first > limit:
            exceptions.append(m)
        assert cumulative[first - 1] >> m == 0
        assert (cumulative[first] >> m) & 1
    assert exceptions == [4, 8, 9, 16]
    print("8192 lengths closed under nesting, 169 cutoffs, 4 small exceptions")


def check_columns():
    probes = 0
    for m in range(37, 16385):
        k = root(m)
        probes += k * (2 ** k - 1)
        assert (k - 1) ** 2 < m <= k ** 2
        assert probes < 2 ** (4 * k) <= 2 ** (m - (k - 1) - 2)
    # Two earlier trials saw future words. The second trial timed out.
    # One current trial probes a third. Forgetting either earlier question
    # changes the corresponding old transcript, even on this short prefix.
    sites = [(38, 0, a) for a in range(4)]
    earlier, timeout, current = ({p} for p in sites[:3])

    def choose(reserved):
        return next(p for p in sites if p not in reserved)

    mark = choose(earlier | timeout | current)
    assert mark == sites[3]
    assert choose(timeout | current) in earlier
    assert choose(earlier | current) in timeout
    assert 38 + 1 < 2 ** root(37)
    assert all(p != mark for p in earlier | timeout | current)
    print("16348 simultaneous budgets, two lost-reservation controls")


def check_waiting():
    # A fixed example overhead allowance. The asymptotic argument chooses
    # its own d from the constant of the compiled inspector simulation.
    d = 10
    for k in range(d + 1, 257):
        assert sum(2 ** (k - d - c) for c in range(1, k - d + 1)) < 2 ** (k - d)
    count = 0
    for c in range(1, 65):
        for j in range(32, 257):
            n = 2 ** j - 2
            m = c * j * j - 2
            k = root(m)
            assert threshold(m + 2, c) == ell(n) == j
            assert n >= m + 2 == c * ell(n) ** 2
            assert c <= k - d
            assert k * k + 2 >= c * j * j > (k - 1) ** 2
            count += 1
    print(f"{count} waiting bounds, 246 geometric budget splits")


def check_clock():
    # Count the delay lower bounds and an idealized two ticks per step.
    # The actual clock has deterministic extra work at each step.
    h = 64
    plateaus = 0
    for c in range(1, 65):
        last_k = delays = last_time = 0
        for s in range(8193):
            k = threshold(s + h, c)
            assert c * (k - 1) ** 2 < s + h <= c * k * k
            assert k >= last_k
            if k > last_k:
                delays += 2 ** k
            else:
                plateaus += 1
            ticks = 2 * s + 1 + delays
            assert 2 ** k <= delays < 2 ** (k + 1)
            assert s + h <= c * ell(ticks) ** 2
            assert last_time < ticks
            last_k, last_time = k, ticks
    print(f"524352 timer bounds, {plateaus} equal-width adjacent times")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    check_addresses()
    check_chains()
    check_columns()
    check_waiting()
    check_clock()
