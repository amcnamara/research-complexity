"""Exact finite checks for the length comparison. No oracle is constructed here."""

from itertools import product
from math import isqrt


def words(k):
    return tuple("".join(bits) for bits in product("01", repeat=k))


def packed(k, accepted):
    h = isqrt(k)
    j = k - h*h
    if not accepted[h] or j > h:
        return "0"
    return ("1" + min(accepted[h]))[j]


def unpack(h, bit):
    if bit(h*h) == "0":
        return None
    return "".join(bit(h*h+j) for j in range(1, h+1))


def older_controls():
    count = ambiguous = 0
    for h in range(5):
        domain = words(h)
        for mask in range(1 << len(domain)):
            chosen = [x for j, x in enumerate(domain) if (mask >> j) & 1]
            bit = lambda k: packed(k, {h: chosen})
            assert unpack(h, bit) == min(chosen, default=None)
            assert all(bit(h*h+j) == "0" for j in range(h+1, 2*h+1))
            # An existential test at each bit need not give the minimum.
            if chosen:
                joined = "".join(max(column) for column in zip(*chosen))
                if len(chosen) == 1:
                    assert joined == chosen[0]
                elif joined != min(chosen):
                    ambiguous += 1
            count += 1
    assert unpack(0, lambda _: "1") == ""
    assert unpack(0, lambda _: "0") is None
    assert unpack(3, lambda k: packed(k, {3: ["001"]})) == "001"
    assert ambiguous
    print("all word sets", count, "bitwise existence fails", ambiguous)


def trials(binary):
    # Three lengths. Each summary assignment is shared by all three runs.
    # Trial responses may be inconsistent with any actual oracle.
    ns = (2, 3, 4)
    if binary:
        options = list(product(*(words(h) for h in ns)))
        hints = list(product(*(sum((words(t) for t in range(h//2+1)), ())
                               for h in ns)))
        codes = words(1)
    else:
        options = list(product("01", repeat=3))
        hints = [("",)*3]
        codes = words(2)
    observed = set()
    probes = set()
    seen = {}

    def run(code, hint, marked):
        vector, probes_here = [], []
        for h, advice in zip(ns, hint):
            acc = h + int("1"+advice, 2)
            for step in range(3):
                # Reuse and copy summary bits between raw probes.
                bit = int(code[(acc+step) % len(code)])
                acc = 5*acc + 7*bit + bit
                j = 2 + acc % 3
                x = format((acc + h) % (1 << j), "0%db" % j)
                addr = (j, str((acc // 3) % 2), x, (acc + step) % 2048)
                probes_here.append(addr)
                acc += 11*(addr in marked)
            vector.append(format(acc % (1 << h), "0%db" % h)
                          if binary else str(acc % 2))
        return tuple(vector), tuple(probes_here)

    for code, hint in product(codes, hints):
        vec, visits = run(code, hint, set())
        seen[code, hint] = vec, visits
        observed.add(vec)
        probes.update(visits)
    assert len(observed) <= len(seen) < len(options)
    assert len(probes) <= len(seen)*9 < 2048
    target = next(z for z in options if z not in observed)
    marked = set()
    for h, entry in zip(ns, target):
        b, x = ("1", entry) if binary else (entry, "0"*h)
        y = next(i for i in range(2048) if (h, b, x, i) not in probes)
        marked.add((h, b, x, y))
    assert marked.isdisjoint(probes)
    # Check every possible final assignment without predicting its dependence
    # on the marked addresses. Check all advice strings independently too.
    for code, hint in product(codes, hints):
        out, path = run(code, hint, marked)
        assert (out, path) == seen[code, hint]
        assert out != target
    # At full information one code can simply index the target.
    assert len(set(options)) == len(options)
    assert len(words(9 if binary else 3)) == len(options)
    print("word" if binary else "flag", "trials", len(seen), "targets", len(options),
          "distinct raw probes", len(probes))


def a(k):
    return (k+1)*(k+1).bit_length()


def num_small(x):
    # Count m >= 1 with m*bit_length(m) <= x.
    lo, hi = 0, x.bit_length()+1
    while hi > lo+1:
        t = (hi+lo)//2
        if t*(1 << (t-1)) <= x:
            lo = t
        else:
            hi = t
    return min((1 << lo)-1, x//lo) if lo else 0


def burst_sum(m):
    # Full width on [2^(2^j), 2*2^(2^j)), one elsewhere, 0 <= k < m.
    out = m
    start = 2
    while start < m:
        end = min(2*start, m)
        out += (end-start)*(end+start-1)//2
        start *= start
    return out


def capacity(x):
    return burst_sum(isqrt(x)) + num_small(x)


def envelope(x):
    total = 0
    while x:
        x //= 2
        total += 2*capacity(x)
    return total


def sum_ceil(n, q):
    # Sum of ceil(h/q) from h=1 through n.
    if n <= 0:
        return 0
    groups, left = divmod(n, q)
    return q*groups*(groups+1)//2 + left*(groups+1)


def check_clocks():
    for k in range(1000):
        assert num_small(a(k)) == k+1
        assert num_small(a(k)-1) == k
        assert a(k) <= (k+1)**2
        # Padded lengths for the simultaneous unary space inclusion.
        for b in (a(k), (k+1)**2, 1 << (k+1)):
            if b < a(k):
                continue
            M = 1
            while M <= k or a(M) < b:
                M *= 2
            m = M + k
            assert m - (1 << (m.bit_length()-1)) == k
            assert b <= a(m) <= 16*b
        for q in range(1, 11):
            assert sum_ceil(k, q)-sum_ceil(k-1, q) == (k+q-1)//q
    for x in range(1025):
        explicit = sum(1 + (k if any(u <= k < 2*u for u in (2, 4, 16, 256)) else 0)
                       for k in range(x))
        assert burst_sum(x) == explicit
        bound = envelope(x)
        assert bound <= 4*x
        for j in range(1, 8):
            assert bound <= 2*j*capacity(x) + 4*(x >> j)
    # Compare the smooth tail and the interior of a full-width burst.
    for start in (2**16, 2**32, 2**64):
        assert 4*burst_sum(2*start) >= (2*start)**2
        assert burst_sum(start*start) <= 4*start*start
    # Exact exponents, no generation of long strings or 2^R.
    # The obvious powers hit the full-width bursts at the linear clock.
    # Move into the gaps, using the lower limit instead of a uniform limit.
    for log_n in (32, 64, 128, 256):
        n = 1 << log_n
        assert envelope(7*(2*n+1)) >= n+1
    for j, D, q in ((1, 1, 1), (1, 7, 1), (2, 3, 2), (2, 9, 5)):
        for log_n in (48, 96, 192, 384, 768, 1536, 3072):
            n = 1 << log_n
            R = D*(2*n+1)**j
            H = envelope(R)
            if j == 1:
                S, B = n+1, 0
            else:
                S = (n+1)*3*n//2
                B = S+n+1-sum_ceil(2*n, q)+sum_ceil(n-1, q)
                assert 2*q*(S-B) >= n*(n+1)
            if H+B >= S or (n+1).bit_length() < 4*D+3:
                continue
            cost = H+B+R+n.bit_length()
            assert cost < (n+1)**2*(n+1).bit_length()
            assert cost.bit_length() <= n
            assert ((2*n+1)**2*(2*n+1).bit_length()+4*n+3).bit_length() <= R
            print("budget", (j, D, q), "log2(n)", log_n, "strict margins")
            break
        else:
            raise AssertionError("sample scale too small")


def prefix_bits(m):
    # Sum floor(i/bit_length(i)) over 1..m by ranges of fixed bit length.
    def total(top, divisor):
        q, r = divmod(top, divisor)
        return q*(q-1)//2*divisor + q*(r+1)

    count = 0
    for b in range(1, m.bit_length()+1):
        count += total(min(m, (1 << b)-1), b) - total((1 << (b-1))-1, b)
    return count


def check_savings():
    direct = 0
    for k in range(1, 10001):
        direct += k//k.bit_length()
        assert prefix_bits(k) == direct
    # Use the upper envelope over the two types of machine in place of H.
    # This only increases the computed q, tightening the fit requirement.
    for D in (1, 3, 7):
        cases = []
        for log_n in (128, 256, 512):
            n = 1 << log_n
            S = 3*n*(n+1)//2
            R = D*(2*n+1)**2
            H, y = 0, R
            while y:
                y >>= 1
                H += 2*(prefix_bits(isqrt(y))+num_small(y))
            J = prefix_bits(2*n+1)-prefix_bits(n)
            q = 1+(H+n+1)//J
            B = S+n+1-q*J
            assert H+B < S
            assert H+S+R+n.bit_length() < (n+1)**2*(n+1).bit_length()
            if q < (n+1).bit_length():
                # q <= bit_length(h+1)-1 ensures q*v(h) <= h.
                assert 0 <= B
                cases.append((log_n, q))
        assert cases
        print("savings upper envelope", D, cases)


def positive_density():
    def width(k):
        return k+1 if k % 3 == 2 else 1

    occupied = set()
    for z in range(11):
        m = 1 << z
        # A list of 3m^2 Boolean answers. Allocate enough rows to cross
        # the intervening rows of width one. Separate overlapping ranges.
        cursor = 0
        received = 0
        for k in range(m, 8*m):
            channel = z % 3
            assert (channel, k) not in occupied
            occupied.add((channel, k))
            top = cursor + width(k)
            if cursor < 3*m*m:
                assert received == cursor
                received += min(3*m*m, top) - cursor
            cursor = top
        assert cursor >= 3*m*m
        assert received == 3*m*m
    print("packing intervals", 11, "disjoint channel and input pairs", len(occupied))


def chunks():
    tests = 0
    for h in range(64):
        for e in range(1, 32):
            x = "".join(str((t*t+3*t+1) % 7 % 2) for t in range(h+1))
            w = (h+e)//e
            chunks = [x.ljust(e*w, "0")[j*w:(j+1)*w] for j in range(e)]
            assert "".join(chunks)[:h+1] == x
            for j in range(e):
                i = e*h+j
                assert divmod(i, e) == (h, j)
                assert 1 <= w == (i//e+e)//e <= i+1
            tests += 1
    # Defects occur on one congruence class per candidate. Completion is late.
    g = [1]
    observed = []
    for j in range(1024):
        e = g[-1]
        detected = next((i for i in range(j+1)
                         if g[i] == e and i % 5 == e % 5 and i+e+7 <= j), None)
        if detected is not None:
            observed.append((e, detected, j))
        g.append(e + (detected is not None))
    assert [e for e, _, _ in observed] == list(range(1, g[-1]))
    assert all(g[i] == g[j] == e and j-i >= 8 for e, i, j in observed)
    print("chunk tests", tests, "delayed increments", len(observed))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use Python with assertions enabled")
    older_controls()
    trials(False)
    trials(True)
    check_clocks()
    check_savings()
    positive_density()
    chunks()
