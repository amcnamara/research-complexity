"""Read back explicitly named two-input tables for the parity restriction."""

from collections import Counter
from itertools import product


def parity(j):
    return j.bit_count() % 2


def record(choices):
    n = len(choices)
    m = 6 * n + 1
    k = (m - 1).bit_length()
    # The last parity y_n comes first. Bank[j] starts at coordinate n.
    y = [None] + [i % n for i in range(1, n + 1)]
    bank = list(range(n, 2 * n))
    t = list(range(2 * n, 4 * n + 1))
    copy = [None] + list(range(4 * n + 1, 5 * n + 1))
    read = [None] + list(range(5 * n + 1, 6 * n + 1))
    S, P = [None] * m, [None] * m
    zero, one = (0, 1, '0000'), (0, 1, '1111')

    def identity(i):
        return i, (i + 1) % m, '0011'

    def both(i, j):
        return i, j, '0001'

    S[t[0]] = one
    S[t[1]] = identity(t[0])
    for j in range(1, 2 * n):
        S[t[j + 1]] = both(t[j], t[j - 1])
    for j in range(2 * n):
        P[t[j]] = identity(t[j + 1])
    P[t[-1]] = zero
    for j, pos in enumerate(bank):
        S[pos] = one if parity(j) else zero
        P[pos] = both(t[1], pos)
    for i, j in enumerate(choices, start=1):
        S[copy[i]] = both(t[2*i - 2], y[i-1]) if i > 1 else zero
        S[read[i]] = both(t[2*i - 2], bank[j])
        S[y[i]] = copy[i], read[i], '0110'
        for pos in (copy[i], read[i]):
            P[pos] = both(t[2*i], pos)
        P[y[i]] = both(t[2*i + 1], y[i]) if i < n else zero

    def pack(A):
        assert all(0 <= i < m and 0 <= j < m and i != j for i, j, _ in A)
        return ''.join(f'{i:0{k}b}{j:0{k}b}{table}' for i, j, table in A)

    return pack(S) + pack(P)


def parse(text, m):
    k = (m - 1).bit_length()
    assert len(text) == 2 * m * (2 * k + 4)
    fields = []
    for start in range(0, len(text), 2 * k + 4):
        s = text[start:start + 2 * k + 4]
        i, j = int(s[:k], 2), int(s[k:2*k], 2)
        assert 0 <= i < m and 0 <= j < m and i != j
        fields.append((i, j, tuple(map(int, s[-4:]))))

    def apply(A, x):
        return tuple(table[2 * x[i] + x[j]] for i, j, table in A)

    return (lambda x: apply(fields[:m], x)), (lambda x: apply(fields[m:], x))


def expected(choices):
    n = len(choices)
    bank = tuple(map(parity, range(n)))
    reads = tuple(map(parity, choices))
    y = [0]
    for r in reads:
        y.append(y[-1] ^ r)
    for length in range(2*n + 2):
        prefix = tuple(int(j < length) for j in range(2*n + 1))
        result = tuple(y[i] * prefix[2*i] for i in range(1, n + 1))
        yield (result[-1:] + result[:-1] + tuple(b * prefix[0] for b in bank) +
               prefix + tuple(y[i] * prefix[2*i+1] for i in range(n)) +
               tuple(reads[i] * prefix[2*i+1] for i in range(n)))


def replay(ell):
    n = 1 << ell
    d, m = ell * n, 6 * n + 1
    records, weights = [], []
    for choices in product(range(n), repeat=n):
        text = record(choices)
        records.append(text)
        S, P = parse(text, m)
        path = list(expected(choices))
        assert path[0] == (0,) * m and P(path[0]) == path[0]
        assert len(set(path)) == 2*n + 2
        for x, y in zip(path, path[1:]):
            assert S(x) == y and P(y) == x
        assert P(S(path[-1])) != path[-1]
        assert path[-1][0] == sum(map(parity, choices)) % 2
        if ell == 1:
            # Full check of all 8192 vertices, including every invalid state.
            tails = {x for x in product((0, 1), repeat=m) if P(S(x)) == x}
            assert tails == set(path[:-1])
        weights.append(2 * path[-1][0] - 1)

    # Exactly d independent column bits, one printed occurrence per bit.
    cols = Counter(zip(*records))
    del cols[('0',) * len(records)], cols[('1',) * len(records)]
    words = [f'{j:0{d}b}' for j in range(1 << d)]
    assert cols == Counter(zip(*words))
    assert sum(weights) == 0 and weights.count(1) == 2 ** (d-1)
    for mask in product('01*', repeat=d):
        total = sum(w for x, w in zip(words, weights)
                    if all(a == '*' or a == b for a, b in zip(mask, x)))
        assert abs(total) == int('*' not in mask)
    print(f'n={n}, m={m}, N={len(records[0])}, d={d}, rows={len(records)}, '
          f'masks={3**d}, mass={weights.count(1)}, all vertices={ell == 1}')


def helper_test(d, a, h):
    """Tight example with a nonempty blocks and h hidden prefix parities."""
    assert 0 <= h < a <= d
    blocks = [range(i, d, a) for i in range(a)]
    totals = [0] * (1 << d)
    for suffix in product((0, 1), repeat=a-h-1):
        moment = 0
        target = 1 ^ (sum(suffix) % 2)
        for x in range(1 << d):
            parities = tuple(sum((x >> j) & 1 for j in block) % 2 for block in blocks)
            if parities[h+1:] != suffix:
                continue
            for state in product((0, 1), repeat=h):
                chain = (0,) + state + (target,)
                if all(chain[i] ^ chain[i+1] == parities[i] for i in range(h+1)):
                    totals[x] += 1
                    moment += 2 * parity(x) - 1
        assert moment == 1 << (d-a+h)
    assert totals == list(map(parity, range(1 << d)))


if __name__ == '__main__':
    replay(1)
    replay(2)
    for blocks in range(1, 9):
        for helpers in range(blocks):
            helper_test(8, blocks, helpers)
    print('36 block and helper counts, all 256 assignments')
