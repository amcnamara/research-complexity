"""Index the bounded permutation lists in generators.md. Points start at zero."""
from itertools import permutations

ORDERED = tuple(permutations(range(3), 2))
SIDE_MIN = 15
MAX_BLOCKS = 3 * 9**6 + 1
BOUND = 145 * MAX_BLOCKS**2


def special(s):
    return ((1 << (3*s)) - 1)**6


def shape(n):
    """Largest usable special size and number of half-size blocks."""
    if n < special(SIDE_MIN):
        return None
    s = SIDE_MIN
    while special(s+1) <= n:
        s += 1
    m = special(s)
    half = m // 2
    r = (n + half - 1) // half
    assert r <= MAX_BLOCKS
    return s, m, r


def degree(n):
    assert n >= 1
    spec = shape(n)
    if spec is None:
        return min(2, n)
    return 145 * spec[-1]**2


def support(n, m, i, j):
    """Ordered list of intervals for one copy on m letters. Never list all letters."""
    half = m // 2
    selected = [(t*half, min((t+1)*half, n)) for t in sorted({i, j})]
    left = m - sum(b-a for a, b in selected)
    ans = list(selected)
    prev = 0
    for a, b in selected + [(n, n)]:
        take = min(a-prev, left)
        if take:
            ans.append((prev, prev+take))
            left -= take
        prev = b
    assert left == 0
    return ans


def matrix_apply(s, kind, line, word):
    if kind == 0:  # identity
        return word
    if kind == 1:  # E_(s,1) with least significant coordinate first
        return (word & 1) << (s-1)
    if kind == 2:  # upper shift
        return word >> 1
    assert kind == 3 and 0 <= line < 1 << (s*s)
    # Row-major binary matrix with the line index in low-order-first bit order.
    return sum((word & (line >> (s*i))).bit_count() % 2 << i for i in range(s))


def axis_image(s, g, x):
    assert s >= SIDE_MIN and 0 <= g < 144 and 0 <= x < special(s)
    axis, slot = divmod(g, 24)
    pair, kind = divmod(slot, 4)
    dst, src = ORDERED[pair]
    k = (1 << (3*s)) - 1
    high, low = divmod(x, k**axis)
    high, digit = divmod(high, k)
    line = high * k**axis + low
    vector = digit+1
    word = (vector >> (s*src)) & ((1 << s) - 1)
    vector ^= matrix_apply(s, kind, line, word) << (s*dst)
    assert 1 <= vector <= k
    return (high*k + vector-1)*k**axis + low


def image(n, g, x):
    assert 0 <= g < degree(n) and 0 <= x < n
    spec = shape(n)
    if spec is None:
        return (x+1) % n if g == 0 else (1-x if x < 2 else x)
    s, m, r = spec
    block_pair, within = divmod(g, 145)
    spans = support(n, m, *divmod(block_pair, r))
    offset = 0
    for a, b in spans:
        if a <= x < b:
            t = offset + x-a
            break
        offset += b-a
    else:
        return x
    if within == 144:
        y = 1-t if t < 2 else t
    else:
        y = axis_image(s, within, t)
    for a, b in spans:
        if y < b-a:
            return a+y
        y -= b-a
    raise AssertionError("support inverse")


def perm(n, g):
    return tuple(image(n, g, x) for x in range(n))


def main():
    for n in range(1, 32):
        for g in range(degree(n)):
            assert sorted(perm(n, g)) == list(range(n))
    # Exhaust the interval layout at toy sizes, including incomplete final blocks.
    layouts = 0
    for m in (3, 5, 9):
        for n in range(m, 3*m+1):
            half = m//2
            blocks = range((n+half-1)//half)
            for i in blocks:
                for j in blocks:
                    points = [x for a, b in support(n, m, i, j) for x in range(a, b)]
                    assert len(points) == len(set(points)) == m
                    assert all(x in points for x in range(n) if x//half in {i, j})
                    layouts += 1
    # Probe the actual, very large sizes by index. No toy expansion inference.
    probes = 0
    for s in (15, 16):
        k = (1 << (3*s)) - 1
        m = special(s)
        for g in range(144):
            for x in (0, 1, m-1, m//2, k**3, k**4+1, 7*m//19):
                assert axis_image(s, g, axis_image(s, g, x)) == x
                probes += 1
        for n in (m, m+1, 3*m+7, special(s+1)-1):
            assert shape(n)[0] == s and degree(n) <= min(n, BOUND)
            r = shape(n)[2]
            for i, j in ((0, 0), (0, r-1), (r-1, r-2)):
                spans = support(n, m, i, j)
                for g in (0, 1, 18, 83, 143, 144):
                    code = 145*(r*i+j) + g
                    for x in [0, n-1, n//2] + [y for a, b in spans for y in (a, b-1)]:
                        assert image(n, code, image(n, code, x)) == x
                        probes += 1
    print(f"{layouts} block layouts, {probes} involution checks at special and padded sizes")


if __name__ == "__main__":
    main()
