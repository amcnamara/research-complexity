"""Exact finite checks of the universal 1/m shift on the whole square.

Decimal arithmetic proposes a rounded Gram completion. Every acceptance test
on the proposed integers and every nonnegative product uses exact arithmetic.
"""

from collections import Counter
from decimal import Decimal, localcontext
from itertools import product
from random import Random

T = 1024


def parity(a, x):
    return (x & a).bit_count() & 1


def shift_columns(n, rows):
    c = sum(1 << i for i in range(n)
            if 2 * sum((a >> i) & 1 for a in rows) > len(rows))
    changed = [a ^ c for a in rows]
    assert all(2 * sum((a >> i) & 1 for a in changed) <= len(rows) for i in range(n))
    return c, changed


def exhaust():
    # All maps with three inputs and three outputs, including copies and zeros.
    equal = unequal = 0
    for rows in product(range(8), repeat=3):
        c, changed = shift_columns(3, rows)
        for x, y in product(range(8), repeat=2):
            z = x ^ y
            alt = sum(parity(a, z) for a in changed)
            cost = 3 * z.bit_count() - sum(parity(a, z) for a in rows)
            if parity(c, z):
                assert cost == 3 * (z.bit_count() - 1) + alt
                unequal += 1
            else:
                assert cost == 3 * z.bit_count() - alt
                equal += 1
    print(f"512 maps, equal={equal}, unequal={unequal}")


def completion(m, gram):
    """gram is the sum before division by T, not the average."""
    q = 32*m
    n = len(gram)
    ix = range(n)
    scaled = [[gram[i][j] * m*m for j in ix] for i in ix]  # q^2 times G
    with localcontext() as ctx:
        ctx.prec = 48
        u = [[Decimal(0)] * n for _ in ix]
        for j in ix:
            for i in range(j + 1):
                a = Decimal((q*q*7*m//8 if i == j else 0) - scaled[i][j])
                a -= sum(u[k][i] * u[k][j] for k in range(i))
                u[i][j] = a.sqrt() if i == j else a / u[i][i]
        rounded = [tuple(map(round, row)) for row in u]
    rem = [[(q*q*m if i == j else 0) - scaled[i][j]
            - sum(row[i]*row[j] for row in rounded) for j in ix] for i in ix]
    for i in ix:
        for j in ix:
            diff = rem[i][j] - (q*q*m//8 if i == j else 0)
            assert 8*abs(diff) < q*q
        assert rem[i][i] >= sum(abs(rem[i][j]) for j in ix if j != i)
    return rounded, rem


def oriented(terms, bits, w):
    for b in (0, 1):
        terms.append(([w * (z == b) for z in bits], [int(z != b) for z in bits]))


def fold(terms, values, size, w, keep_bit):
    start = len(terms)
    k = size
    while k > 1:
        c = k // 2
        pos = [max(0, z-c) for z in values]
        neg = [max(0, c-z) for z in values]
        terms.append(([4*w*z for z in pos], neg))
        terms.append(([4*w*z for z in neg], pos))
        values = [abs(z-c) for z in values]
        k -= c
    if k and not keep_bit:
        oriented(terms, values, w)
    assert len(terms) - start <= 2 * (max(0, size-1).bit_length() + int(not keep_bit))


def score(terms, row, bits, w, keep_bit):
    size = sum(map(abs, row))
    offset = sum(max(0, -r) for r in row)
    values = [offset + sum(a*b for a, b in zip(row, x)) for x in bits]
    assert 0 <= min(values) <= max(values) <= size
    fold(terms, values, size, w, keep_bit)


def collect(terms, rem, bits):
    for i, row in enumerate(rem):
        center = sum(max(0, a) for j, a in enumerate(row) if i != j)
        side = [x[i] for x in bits]
        vals = [sum(a*b for a, b in zip(x, row)) - center for x in bits]
        assert all(v*(2*b-1) >= 0 for b, v in zip(side, vals))
        for b in (0, 1):
            left = [abs(v) * (s == b) for v, s in zip(vals, side)]
            right = [int(s != b) for s in side]
            terms.extend([(left, right), (right, left)])


def light_block(terms, rows, idx, words, rng):
    n = len(idx)
    m = len(rows)
    assert 1 <= n <= m
    ix = range(n)
    bits = [[(x >> k) & 1 for k in idx] for x in words]
    lifts = Counter()
    for a in rows:
        mask = [(a >> k) & 1 for k in idx]
        for _ in range(T):
            lifts[tuple(b*rng.choice((-1, 1)) for b in mask)] += 1
    assert sum(lifts.values()) == T*m
    gram = [[sum(w*r[i]*r[j] for r, w in lifts.items()) for j in ix] for i in ix]
    assert all(2*gram[i][i] <= T*m for i in ix)
    rounded, rem = completion(m, gram)
    start = len(terms)
    collect(terms, rem, bits)
    for r, w in lifts.items():
        score(terms, r, bits, w*m*m, True)
    for r in rounded:
        assert sum(map(abs, r))**2 <= (33*n*m)**2*m
        score(terms, r, bits, 1, False)
    return len(terms)-start


def merge(terms, first, second, words, w):
    # Charge incoming disagreements minus outgoing disagreement.
    states = [(parity(first, x), parity(second, x)) for x in words]
    for a, b in product((0, 1), repeat=2):
        terms.append(([2*w*(s == (a, b)) for s in states],
                      [int(s == (1-a, 1-b)) for s in states]))


def prefix(terms, mask, n, words, w):
    first = 0
    for i in range(n):
        bit = 1 << i
        if not (mask & bit):
            oriented(terms, [parity(bit, x) for x in words], w)
        else:
            if first:
                merge(terms, first, bit, words, w)
            first ^= bit
    assert first == mask


def restrict(terms, raw, bits, flip):
    for b in (0, 1):
        for u, v in raw:
            left = [a*(s == b) for a, s in zip(u, bits)]
            right = [a*(s == (b ^ flip)) for a, s in zip(v, bits)]
            if any(left) and any(right):
                terms.append((left, right))


def check(raw, words, rows, scale):
    for u, v in raw:
        assert min(u) >= 0 and min(v) >= 0
        assert all(a*b == 0 for a, b in zip(u, v))
    goal = [scale * (len(rows)*z.bit_count() - sum(parity(a, z) for a in rows))
            for z in words]
    for x, y in product(words, repeat=2):
        assert sum(u[x]*v[y] for u, v in raw) == goal[x ^ y]


def replay(n, rows):
    rng = Random(7121 + 13*n + sum(rows))
    words = range(1 << n)
    m = len(rows)
    scale = (32*m)**2
    mask, changed = shift_columns(n, rows)
    parts = []
    width = []
    done = 0
    for start in range(0, n, m):
        idx = range(start, min(start+m, n))
        block = sum(1 << i for i in idx)
        width.append(light_block(parts, changed, idx, words, rng))
        if done:
            for a in changed:
                merge(parts, a & done, a & block, words, scale)
        done |= block
    assert len(parts) == sum(width) + 4*m*(len(width)-1)
    check(parts, words, changed, scale)
    opposite = []
    prefix(opposite, mask, n, words, m*scale)
    for a in changed:
        oriented(opposite, [parity(a, x) for x in words], scale)
    assert len(opposite) <= 4*n + 2*m
    bits = [parity(mask, x) for x in words]
    final = []
    restrict(final, parts, bits, 0)
    restrict(final, opposite, bits, 1)
    check(final, words, rows, scale)
    assert len(final) <= 2*len(parts) + 8*n + 4*m
    print(f"N={n}, m={m}, heavy={mask:b}, block widths={width}, "
          f"terms={len(final)}, pairs={len(words)**2}")


if __name__ == "__main__":
    exhaust()
    replay(1, [0])
    replay(4, [15])
    replay(4, [13, 13, 13, 13])
    replay(5, [1, 3, 7, 15, 31])
    replay(6, [3, 5, 6, 9])  # includes a column of weight exactly m/2
    replay(6, [27, 52, 45, 53, 43, 7])
    replay(7, [63, 77, 110])
    replay(5, [1, 2, 4, 8, 16, 0, 0])
