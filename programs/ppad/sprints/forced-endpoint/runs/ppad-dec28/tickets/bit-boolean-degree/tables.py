"""Exhaust the printed two-input tables for the small sorted matchings."""

from itertools import combinations, product
from math import comb

AND_NOT = (0, 0, 1, 0)
OR = (0, 1, 1, 1)


def gate(i, j, table):
    assert i != j and len(table) == 4
    return i, j, table


def projection(i):
    # All indices here are zero-based. Negative numbers stand for constants.
    if i < 0:
        return gate(0, 1, (int(i == -2),) * 4)
    return gate(i, int(i == 0), (0, 0, 1, 1))


def maps(m, A, B, sigma, b, guards=True):
    n = m // 2
    zero, one = -1, -2
    pairs = list(zip((0,) + A, B, strict=True))
    # Slot j of the reversed head lies at physical coordinate n+1-j.
    encode = [next((a or one for a, v in pairs if v >= j), zero)
              for j in range(n, 0, -1)]
    decode = [next((n + 1 - v for a, v in pairs if a >= i), zero)
              for i in range(1, n + 1)]
    S = [projection(one if b else zero), *map(projection, encode)]
    P = [projection(decode[0] if sigma else zero), *map(projection, decode)]
    for i in range(1, n):
        S.append(gate(i + 1, n + i, AND_NOT) if guards else projection(zero))
        u = decode[i - 1]
        P.append(gate(u, n + i, OR) if u >= 0 else projection(n + i))
    while len(S) < m:
        S.append(projection(zero))
        P.append(projection(zero))
    return S, P


def printed(m, maps_pair):
    # One binary name per slot, two slots per record, four table entries.
    width = (m - 1).bit_length()
    size = 0
    for F in maps_pair:
        assert len(F) == m
        for i, j, table in F:
            assert 0 <= i < m and 0 <= j < m and i != j
            assert len(table) == 4 and set(table) <= {0, 1}
            size += 2 * width + len(table)
    return size


def evaluate(F, u):
    return tuple(tab[2 * u[i] + u[j]] for i, j, tab in F)


def inspect(m, pair):
    S, P = pair
    s = (0,) * m
    assert evaluate(P, s) == s
    assert evaluate(S, s) != s
    assert evaluate(P, evaluate(S, s)) == s
    edges = set()
    for u in product(range(2), repeat=m):
        v = evaluate(S, u)
        if evaluate(P, v) == u:
            edges.add((u, v))
    return edges


def tail(m, sigma, a):
    n = m // 2
    return ((sigma * int(a > 0),) + (1,) * a + (0,) * (n - a)
            + (1,) * a + (0,) * (m - n - 1 - a))


def head(m, b, v):
    n = m // 2
    return (b,) + (0,) * (n - v) + (1,) * v + (0,) * (m - n - 1)


def check(m):
    n = m // 2
    total = mixed = 0
    for k in range(1, n + 1):
        for A, B, sigma, b in product(combinations(range(1, n), k - 1),
                                      combinations(range(1, n + 1), k),
                                      range(2), range(2)):
            pair = maps(m, A, B, sigma, b)
            assert printed(m, pair) == 2 * m * (2 * (m - 1).bit_length() + 4)
            edges = inspect(m, pair)
            assert edges == {(tail(m, sigma, a), head(m, b, v))
                             for a, v in zip((0,) + A, B, strict=True)}
            tails = {u for u, _ in edges}
            heads = {v for _, v in edges}
            assert tails.isdisjoint(heads)
            assert len(tails) == len(heads) == k
            colours = {v[0] for v in (heads | tails) - {(0,) * m}}
            assert colours == ({b} if k == 1 else {sigma, b})
            total += 1
            mixed += len(colours) == 2
    assert total == 4 * comb(2 * n - 1, n)
    print(f"m={m}: {total} descriptions, {mixed} mixed, {total * 2**m} tails tested")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for m in range(4, 12):
        check(m)
    bad = maps(8, (1, 2, 3), (1, 2, 3, 4), 0, 1, guards=False)
    assert len(inspect(8, bad)) == 8
    print("Dropping the guards at n=4 admits eight tails instead of four.")
