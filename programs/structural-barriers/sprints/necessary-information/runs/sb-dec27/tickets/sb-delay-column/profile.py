"""Inspect a finite version by counting actual named patterns as bit masks.
The large tests check exact scales on powers of two without building tables.
"""
from itertools import combinations, product
from math import comb, isqrt


def small(a, k, w):
    m = 2**a
    all_rows = (1 << m)-1
    red = (1 << (m//4))-1
    blue = all_rows ^ red
    digits = [sum(1 << x for x in range(m) if x >> j & 1)
              for j in reversed(range(a))]
    y = digits[2:]
    assert 2*(k-1) < len(y) and k >= 3
    parity = 0
    for mask in y:
        parity ^= mask
    short = 0
    for mask in y[:k-3]:
        short ^= mask
    test = (parity & red) | (short & blue)
    rest = [(u ^ (all_rows*p)) & (v ^ (all_rows*q))
            for u, v in combinations(y, 2) for p, q in product(range(2), repeat=2)]
    # Use diverse pairs also with a reduced data alphabet.
    if w < a*a:
        rest = rest[::max(1, len(rest)//w)]
    base = digits + [0] + rest[:w-1]
    assert len(base) == a+w
    for t in (test, test ^ red):
        columns = base + [t]
        assert len(set(columns + [x ^ all_rows for x in columns])) == 2*len(columns)

    checks = 0
    # Only counts involving the changed column can differ. Compare both
    # signs conditional on every pattern of the remaining tests.
    for d in range(k):
        for subset in combinations(base, d):
            cells = [all_rows]
            for col in subset:
                cells = [z for x in cells for z in (x & col, x & ~col)]
            for mask in cells:
                assert (test & mask).bit_count() == ((test ^ red) & mask).bit_count()
                checks += 1
    # On the blue set the other members must have a point mass in
    # each conditional cell used in the proof.
    forced = 0
    for t in [test, *base[a+1:]]:
        support = [j for j in range(a-2) if any(
            ((t >> x) ^ (t >> (x ^ (1 << j)))) & 1 for x in range(m//4, m))]
        assert 2 + len(support) + 1 <= k
        for head in (1, 2, 3):
            cells = [red << (head*m//4)]
            for j in support:
                cells = [z for x in cells for z in (x & digits[-1-j], x & ~digits[-1-j])]
            for cell in cells:
                assert cell and (cell & t) in (0, cell)
                forced += cell.bit_count()
    assert forced == w*3*m//4
    print(a, k, w, "conditional counts", checks, "forced entries", forced)


def scales(loga):
    a = 2**loga
    k = a//2 - isqrt(a*loga-1)-1
    m = 2**a
    c = a+1+a*a
    assert k >= 5 and 2*(k-1) < a-2 and 4*comb(a-2, 2) >= a*a-1
    width = 2**(loga**2)
    b = loga**3
    assert width < m//8 and b < c and b*(m//(a*a)) < (3*m//4)
    # Worst possible endpoints across all sign choices in the layout.
    p0 = 2*c + m//8
    early = p0 + 2*m + m//8
    r0 = early + 2*(c//2) + m//4
    late = r0 + 2*m + m//4
    assert p0 + 2*m - 1 + width < early
    assert r0 - p0 > width and 2*c - 1 + width < early
    assert late + 2*(c-c//2) + m//4 == 5*m + 4*c
    print("a", a, "k", k, "columns", c, "distribution bound denominator", b)


if __name__ == "__main__":
    small(11, 5, 12)
    for exponent in (6, 8, 10, 14):
        scales(exponent)
