"""Exact integer outer products for both letter comparisons."""


def parity(a):
    return a.bit_count() & 1


def image(cols, x):
    out = 0
    for j, c in enumerate(cols):
        if (x >> j) & 1:
            out ^= c
    return out


def oriented(terms, z, w):
    for bit in (0, 1):
        terms.append(([w * (v == bit) for v in z], [int(v != bit) for v in z]))


def prefix(terms, bits, w):
    """Charge a sum of bit distances minus the distance of their XOR."""
    z = bits[0]
    for nxt in bits[1:]:
        for state in range(4):
            a, b = divmod(state, 2)
            terms.append(([2*w*((u, v) == (a, b)) for u, v in zip(z, nxt)],
                          [int(u != a and v != b) for u, v in zip(z, nxt)]))
        z = [u ^ v for u, v in zip(z, nxt)]
    return z


def fold(terms, values, w, keep_bit):
    """Factor the decrease in the square, optionally charging the final bit."""
    start = len(terms)
    a = min(values)
    z = [v-a for v in values]
    k = max(z)
    steps = max(0, k-1).bit_length()
    while k > 1:
        c = k//2
        left = [max(0, v-c) for v in z]
        right = [max(0, c-v) for v in z]
        terms.append(([4*w*v for v in left], right))
        terms.append(([4*w*v for v in right], left))
        z = [abs(v-c) for v in z]
        k -= c
    assert len(terms) == start + 2*steps
    assert len({(u-v) % 2 for u, v in zip(values, z)}) == 1
    if k and not keep_bit:
        oriented(terms, z, w)


def check(terms, n, target):
    size = 1 << n
    out = [[0]*size for _ in range(size)]
    for u, v in terms:
        assert len(u) == len(v) == size and min(u) >= 0 and min(v) >= 0
        assert all(a*b == 0 for a, b in zip(u, v))
        pos = [(j, b) for j, b in enumerate(v) if b]
        for row, a in zip(out, u):
            if a:
                for j, b in pos:
                    row[j] += a*b
    for x, row in enumerate(out):
        for y, value in enumerate(row):
            assert value == target(x, y), (x, y, value, target(x, y))
    return size**2
