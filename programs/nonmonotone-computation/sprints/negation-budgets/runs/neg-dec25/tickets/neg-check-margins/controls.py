"""Independent finite challenges for neg-check-margins. Run with assertions on."""

from functools import cache
from math import comb, isqrt


def variables(m):
    # Wire bit x gives the output on assignment x. Build the periodic words.
    full = (1 << (1 << m)) - 1
    inputs = []
    for i in range(m):
        length = 1 << i
        word = ((1 << length) - 1) << length
        for k in range(i + 1, m):
            word |= word << (1 << k)
        inputs.append(word)
    return inputs, full


def invert(p):
    """Execute a bitonic network, count search and reverse pass on every row."""
    n = 1 << p
    slots, one = variables(n - 1)
    original = slots + [0]
    data, steps = original[:], []
    used = 0

    def merge(start, size, down):
        if size < 2:
            return
        half = size // 2
        for i in range(start, start + half):
            a, b = (i + half, i) if down else (i, i + half)
            x, y = data[a], data[b]
            steps.append((a, b, x, y))
            data[a], data[b] = x & y, x | y
        merge(start, half, down)
        merge(start + half, half, down)

    def sort(start, size, down):
        if size > 1:
            sort(start, size // 2, True)
            sort(start + size // 2, size // 2, False)
            merge(start, size, down)

    sort(0, n, True)
    assert len(steps) == n*p*(p+1)//4
    assert data[-1] == 0
    assert all(x | y == x for x, y in zip(data, data[1:]))
    used += 2 * len(steps)
    active = [one]
    for r in range(p):
        half = n >> (r+1)
        answer = 0
        for i, live in enumerate(active):
            answer |= live & data[(2*i+1)*half-1]
        negative = one ^ answer  # the only NOT in this round
        used += 4*len(active) + 1
        active = [x & sign for x in active for sign in (negative, answer)]
    for weight, indicator in enumerate(active):
        assert indicator.bit_count() == comb(n-1, weight)
    inverse = []
    word = 0
    for indicator in active:
        word |= indicator
        inverse.append(word)
    used += n
    assert inverse == [one ^ x for x in data]
    for i, j, x, y in reversed(steps):
        lo, hi = inverse[i], inverse[j]
        inverse[i], inverse[j] = hi | (y & lo), hi | (x & lo)
        used += 4
        assert inverse[i] == one ^ x and inverse[j] == one ^ y
    assert inverse == [one ^ x for x in original]
    assert used == 6*len(steps) + 4*(n-1) + p + n
    return 1 << (n-1)


def monotone_tables(m):
    for table in range(1 << (1 << m)):
        if all(not ((table >> x) & 1) or ((table >> (x | (1 << i))) & 1)
               for x in range(1 << m) for i in range(m)):
            yield table


def bands(m):
    """Every nonempty band for every increasing truth table, with both signs used."""
    inputs, full = variables(m)
    row = list(range(1 << m))
    all_indices = (1 << m) - 1
    checks = 0
    for f in monotone_tables(m):
        yes = [a for a in row if f >> a & 1]
        for low in range(m+1):
            for width in range(1, m+2-low):
                @cache
                def clip(cleared):
                    left = width - cleared.bit_count()
                    def threshold(k):
                        return sum(1 << a for a in row
                                   if (a & (all_indices ^ cleared)).bit_count() >= k)
                    if not left:
                        return threshold(low)
                    plus = [0 if cleared >> j & 1 else x for j, x in enumerate(inputs)]
                    minus = [full if cleared >> j & 1 else clip(cleared | (1 << j))
                             for j in range(m)]
                    # Full signed minterms. An inconsistent pair of signs can
                    # change a minterm, so a test of the replacement is needed.
                    value = 0
                    for a in yes:
                        term = full
                        for j in range(m):
                            term &= (plus if a >> j & 1 else minus)[j]
                        value |= term
                    return threshold(low+left) | (threshold(low) & value)
                out = clip(0)
                assert clip.cache_info().currsize == sum(comb(m, i) for i in range(width+1))
                for a in row:
                    assert (out >> a & 1) == (a.bit_count() >= low+width or
                                               (a.bit_count() >= low and f >> a & 1))
                    checks += 1
                clip.cache_clear()
    return checks


def lengths():
    lengths_checked = tails = 0
    for k in (2, 3, 5, 8, 16):
        q = (8*k*k-1).bit_length()
        for r in range(6, 16):
            for L in (2**r-1, 2**r, 2**r+1):
                h = L//k
                if h < 4*k*k:
                    continue
                jmax = isqrt(h)
                H = L - (L.bit_length()-1)
                assert q+3*jmax < H
                live = total = 0
                caps = []
                for j in range(1, jmax+1):
                    m = k*j*h
                    w = h//(k*j)
                    copies = 1 << (H-q-3*j)
                    live += copies*m
                    total += copies
                    assert 1 <= w <= m and m//w <= 2*(k*j)**2
                    caps.append(copies*(m//w))
                assert total <= 1 << H
                for n in (1 << L, (1 << (L+1))-1):
                    assert n.bit_length()-1 == L and 2*live < n
                    lengths_checked += 1
                for c in range(-2, jmax+2):
                    assert 4 * sum(caps[max(0,c):]) <= (1 << (H-c))
                    tails += 1
    return lengths_checked, tails


def binomials():
    checked = 0
    for q in range(1, 33):
        for h in range(97):
            acc = 0
            for i in range(h//q+1):
                acc += comb(q*h, i)
                assert acc <= 4**h
                checked += 1
    return checked


def support():
    """Check support deletion, projection and new sensitivities on small cubes."""
    cases = 0
    m = 4
    top = (1 << m)-1
    for f in monotone_tables(m):
        if f == 0 or f == (1 << (1 << m))-1:
            continue
        def value(x):
            return f >> x & 1
        live = [1 << i for i in range(m)
                if any(value(x) != value(x | (1 << i)) for x in range(top+1))]
        assert all(value(x) == value(x & sum(live)) for x in range(top+1))
        # Two reduced copies and one fresh bit.
        def padded(y):
            answer = y >> (2*len(live)) & 1
            for _ in range(2):
                x = sum(mask for i, mask in enumerate(live) if y >> i & 1)
                answer |= value(x)
                y >>= len(live)
            return answer
        n = 2*len(live)+1
        for i in range(n):
            assert any(padded(y) != padded(y | (1 << i)) for y in range(1 << n))
        cases += 1
    return cases


def last_cut():
    # Each block is an AND of two bits. Use as rank the count of first
    # bits among the first t-1 blocks, only as an abstract rank example.
    blocks = 0
    for p in range(10):
        t = 1 << p
        base = 0
        for i in range(t):
            errors = []
            for pair in range(4):
                rank = base + int(i < t-1 and pair & 1)
                y = int(pair == 3)
                passes = 2*rank+y >= 2*base+1
                if passes != y:
                    errors.append((pair, rank))
            if i == t-1:
                assert not errors
            else:
                assert errors == [(1, base+1)]
                base += 1
            blocks += 1
        assert base == t-1
    return blocks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("inverter assignments", sum(invert(p) for p in range(5)))
    print("band rows", sum(bands(m) for m in range(1, 5)))
    print("binomial sums", binomials())
    print("length endpoints and tail budgets", lengths())
    print("nonconstant functions and rank steps", support(), last_cut())
