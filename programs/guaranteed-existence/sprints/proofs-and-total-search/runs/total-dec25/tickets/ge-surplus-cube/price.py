"""Verify the upper identity pointwise and price its terms without merging."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def columns(n, m):
    # Bit index i*n+j is cell (i,j). Yield source type, positive and negative masks.
    rows = [[1 << (i*n+j) for j in range(n)] for i in range(m)]
    holes = list(zip(*rows))
    for row in rows:
        yield 0, 0, sum(row)
    for kind, lines in enumerate((holes, rows), start=1):
        for line in lines:
            for i, j in combinations(range(len(line)), 2):
                yield kind, line[i] | line[j], sum(line[:i])


def check(n, m):
    d = m-n
    holes = [sum(1 << (i*n+j) for i in range(m)) for j in range(n)]
    terms = []
    price = [0, 0, 0]
    for kind, pos, neg in columns(n, m):
        for bits in product((0, 1), repeat=n):
            mask = sum(h*b for h, b in zip(holes, bits))
            if mask & pos:
                continue
            s = sum(bits)
            c = F((-1)**(s+(kind == 2)), d*comb(d+s, s))
            price[kind] += abs(c)
            terms.append((kind, pos, neg | mask, c))
    count = 1 << (n*m)
    for board in range(count):
        is_map = all(((board >> (i*n)) & ((1 << n)-1)).bit_count() == 1
                     for i in range(m))
        total = 0
        for kind, pos, neg, c in terms:
            if board & pos == pos and not board & neg:
                assert not is_map or kind == 1
                total += c
        assert total == 1
    assert price == prices(n, m)
    print(f"n={n} m={m} boards={count} terms={len(terms)} "
          f"empty={price[0]} collision={price[1]} row={price[2]}")


def prices(n, m):
    d = m-n
    def integral(q):
        return sum(F(comb(q, k), d*comb(d+k, k)) for k in range(q+1))

    def tail(j):
        return F(sum(comb(m-j, k) for k in range(n-j+1)), 2**(m-j))

    beta = F(comb(m-2, d-1), n*n*2**(m-2))
    C = n*comb(m, 2)*integral(n-1)
    L = m*comb(n, 2)*integral(n-2)
    assert C*beta == tail(1)*F(m, n)
    assert L/C == tail(2)/(2*tail(1))
    if m == 2*n:
        assert C*beta == 1
        if n > 2:
            assert L/C > F(1, 4)
    return [m*integral(n), C, L]


if __name__ == "__main__":
    for size in ((2, 4), (3, 4), (3, 5)):
        check(*size)
    for n in range(2, 51):
        for m in range(n+1, 3*n+1):
            prices(n, m)
    print("All prices verified for 2 ≤ n ≤ 50 and n < m ≤ 3n.")
