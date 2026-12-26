"""Exhaust the local majority test and check the need for total monotonicity."""

from itertools import product


def increasing(table, n):
    return all(
        table[x] <= table[x | (1 << i)] for x in range(1 << n) for i in range(n)
    )


def step(b, q, m, t):
    return [
        int(b[x] and sum(q[x & ~(1 << i)] for i in range(m)) >= m - t + 1)
        for x in range(1 << m)
    ]


def audit(m):
    words = range(1 << m)
    t = (m + 1) // 2
    tables = [z for z in product((0, 1), repeat=1 << m) if increasing(z, m)]
    eligible = checks = 0
    short = [0] * (m - t + 1)
    for a, b in product(tables, repeat=2):
        if any(u > v for u, v in zip(a, b)):
            continue
        h = [(a if x.bit_count() >= t else b)[x] for x in words]
        if not increasing(h, m):
            continue
        eligible += 1
        q = b
        for d in range(m - t + 1):
            short[d] += sum(
                not h[x] and x.bit_count() == t + d and q[x] for x in words
            )
            q = step(b, q, m, t)
            out = [u or v for u, v in zip(a, q)]
            assert increasing(out, m)
            for x in words:
                assert out[x] >= h[x]
                if not b[x] or x.bit_count() <= t + d:
                    assert out[x] == h[x]
                checks += 1
    return eligible, checks, short


def promise_only():
    # Bits in order from low to high are x, y, z.  The guard supplies z = y.
    b = [int(bool(v & 3)) for v in range(8)]
    a = [v & 1 for v in range(8)]
    h = [(a if v.bit_count() >= 2 else b)[v] for v in range(8)]
    for x, y in product(range(2), repeat=2):
        assert h[x + 2 * y + 4 * y] == x
    assert not increasing(h, 3)
    assert h[2] == 1 and h[6] == 0 and step(b, b, 3, 2)[2] == 1


def cover():
    # f(x) is AND on two bits. Each code fails on a different maximal zero.
    a = [v & 1 for v in range(32)]
    b = [int(bool(v & 1) or (v >> 1).bit_count() >= 3) for v in range(32)]
    h = [(a if v.bit_count() >= 3 else b)[v] for v in range(32)]
    assert h == a
    q = step(b, b, 5, 3)
    answers = []
    for i in range(2):
        code = [int(x == 3) + 30 * ((x >> i) & 1) for x in range(4)]
        assert [h[v] for v in code] == [0, 0, 0, 1]
        answers.append([a[v] or q[v] for v in code])
    assert answers == [[0, 1, 0, 1], [0, 0, 1, 1]]
    assert [u and v for u, v in zip(*answers)] == [0, 0, 0, 1]


if __name__ == "__main__":
    total = 0
    for m in range(1, 5):
        eligible, checks, short = audit(m)
        print(m, eligible, checks, short)
        total += checks
    assert total == 168074
    promise_only()
    cover()
