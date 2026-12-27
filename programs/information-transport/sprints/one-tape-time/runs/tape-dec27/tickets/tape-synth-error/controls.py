"""Small fixed incidence checks, not a language implementation.

Run with python3 -B controls.py. The tiny field and interval lengths test
algebra, indexing and counts, not the asymptotic machine time or error.
"""

from collections import Counter
from itertools import product


# First irreducible of degree two is X^2 + X + 1, binary label 2 for X.
BASE = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def mul(x, y):
    """In the fixed field with T^2 = T + X over the four-element field."""
    a, b = x % 4, x // 4
    c, d = y % 4, y // 4
    bd = BASE[b][d]
    lo = BASE[a][c] ^ BASE[2][bd]
    hi = BASE[a][d] ^ BASE[b][c] ^ bd
    return lo + 4 * hi


def powers(beta, count):
    out = [1]
    for _ in range(count - 1):
        out.append(mul(beta, out[-1]))
    return out


M, Q, R, L, T = 18, 4, 2, 16, 4
PAD = M - L
SPLIT = M - T
POINT = M + T + PAD
MOMENT = POINT + Q
CHECKS = MOMENT + R


def literal_rows(data):
    """Expand the comparator's check rows on one fixed-size fixture."""
    x, other, y = data[:M], data[M:2*M][::-1], data[2*M:]
    diff = [a ^ b for a, b in zip(x, other)]
    rows = [a ^ b for a, b in zip(x, y)][::-1] + diff[SPLIT:] + diff[:PAD]
    raw = x[SPLIT:] + diff[PAD:SPLIT]
    cells = [2 * raw[i] + raw[i + 1] for i in range(0, L, 2)]
    v, z = cells[:Q], cells[Q:]
    rows += [z[a] ^ BASE[a][v[a]] for a in range(Q)]
    rows += [v[0] ^ v[1] ^ v[2] ^ v[3],
             v[1] ^ BASE[2][v[2]] ^ BASE[3][v[3]]]
    assert len(rows) == CHECKS
    return rows


def indexed_column(physical, beta, w):
    """One incidence column in stream order, with the doubled moment sum."""
    block, i = divmod(physical, M)
    if block == 1:
        i = M - 1 - i
    bit = 0 if block == 1 else w[M - 1 - i]
    if block == 2:
        return bit
    if i < PAD:
        return bit ^ w[M + T + i]
    if i >= SPLIT:
        bit ^= w[M + i - SPLIT]
        if block == 1:
            return bit
        offset = i - SPLIT
    else:
        offset = T + i - PAD
    a, basis = (offset // 2) % Q, 2 >> (offset % 2)
    if offset >= 2 * Q:
        return bit ^ mul(w[POINT + a], basis)
    summed = 1 ^ mul(a, beta)
    weight = mul(w[POINT + a], a) ^ mul(w[MOMENT], summed)
    return bit ^ mul(basis, weight)


def indexing():
    field = range(16)
    assert all({mul(a, x) for x in field} == set(field) for a in range(1, 16))
    assert all(powers(x, 17)[16] == x for x in field)
    # Two information values define a degree-at-most-one polynomial.
    # Use a nonconstant mask with nonzero padding and both bit orders.
    f = [int(x) for x in '10101100110101']
    assert len(f) == SPLIT
    for u0, u1 in product(range(4), repeat=2):
        v = [u0 ^ BASE[u0 ^ u1][a] for a in range(Q)]
        z = [BASE[a][v[a]] for a in range(Q)]
        bits = [int(b) for x in v + z for b in f'{x:02b}']
        x = f + bits[:T]
        masked = [a ^ b for a, b in zip(f, [0] * PAD + bits[T:])]
        middle = (masked + bits[:T])[::-1]
        assert not any(literal_rows(x + middle + x))
    count = 0
    for j in range(3 * M):
        rows = literal_rows([int(i == j) for i in range(3 * M)])
        assert any(rows)
        for beta in field:
            w = powers(beta, CHECKS)
            literal = 0
            for row, weight in zip(rows, w):
                literal ^= mul(row, weight)
            assert literal == indexed_column(j, beta, w)
            count += 1
    print(f'16 legal fixtures, {count} column evaluations including zero and one')


def interval():
    # A separate seven-bit polynomial check on a single fixed interval.
    ell = 7
    changes = range(1, 1 << ell)
    hits = Counter()
    ranks = Counter()
    for beta in range(16):
        w = powers(beta, ell)
        values = [0]
        for weight in w:
            values += [x ^ weight for x in values]
        degree = 1
        orbit = mul(beta, beta)
        while orbit != beta:
            degree += 1
            orbit = mul(orbit, orbit)
            assert degree <= 4
        assert len(set(values)) == 1 << degree
        ranks[degree] += 1
        accepted = [i for i in changes if values[i] == 0]
        assert len(accepted) == (1 << (ell - degree)) - 1
        hits.update(accepted)
        # Every schedule permits a reversible translation of the uniform law.
        delta = accepted[0]
        assert sorted(u ^ delta for u in range(128)) == list(range(128))
        assert all(values[u ^ delta] == values[u] and u ^ delta != u
                   for u in range(128))
    assert ranks == {1: 2, 2: 2, 4: 12}
    assert sum(hits.values()) == 272 and max(hits.values()) == ell - 1
    print('16/16 adaptive, at most 6/16 fixed, 272/2048 uniform false hits')


def endpoints():
    for b in range(1, 201):
        q = 1 << b
        t = q * b // 2
        for m in (4 * t, 4 * (b + 1) * q - 1):
            n = 2 * m + t
            h = (n + 1023) // 1024
            ell = n - 1023 * h
            assert n < 33 * t and h - 1024 < ell <= h
            assert m + t + m - 4 * t + q + q // 2 <= 2 * m
            if b >= 26:
                # For c=3, s <= 2(c+1) ceil(log2(4m+1)).
                assert t > 16 * h and ell > 1024 * (8 * (4*m + 1).bit_length() + 1)
    print('400 parameter endpoints')


if __name__ == '__main__':
    indexing()
    interval()
    endpoints()
