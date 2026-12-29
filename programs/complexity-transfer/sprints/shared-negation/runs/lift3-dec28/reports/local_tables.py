"""Finite tests of the branch and table argument. Run with Python 3.12+."""
from itertools import combinations, product
from math import comb


def dot(a, b):
    return (a & b).bit_count() % 2


def totals(pairs):
    """Include zero. Return all sums over the binary field."""
    out = [(0, 0)]
    for x, t in pairs:
        out += [(a ^ x, b ^ t) for a, b in out]
    return out


def supports(n, q):
    yield 0
    for k in range(1, q + 1):
        for z in combinations(range(n), k):
            yield sum(1 << i for i in z)


def run(n, checks, p, b, q):
    # Check the distance against the required price, including the right side.
    assert all(any(dot(u, x) != t for x, t in checks) for u in range(1 << n))
    for k in range(1, (p + 1) * b + 1):
        for part in combinations(checks, k):
            x, y = totals(part)[-1]
            assert (x == y == 0) or x.bit_count() > (p + 1) * q

    local = list(combinations(checks, b))
    choices = set(pair for block in local for pair in totals(block))
    cases = tables = largest = 0
    for probes in product(range(1 << n), repeat=p):
        # At the start only the zero tag is covered.
        words = totals([(x, 1 << i) for i, x in enumerate(probes)])
        fixed = 0
        tags = {0: 0}
        for _ in range(p + 1):
            new = next(((h, t, (x ^ z) & ~fixed)
                        for z, h in words for x, t in choices
                        if h not in tags and ((x ^ z) & ~fixed).bit_count() <= q), None)
            if new is None:
                break
            h, t, extra = new
            fixed |= extra
            tags.update({i ^ h: v ^ t for i, v in tags.items()})
        assert new is None and fixed.bit_count() <= p * q
        largest = max(largest, fixed.bit_count())
        ans = next(v for v in range(1 << p)
                   if all(dot(h, v) == t for h, t in tags.items()))
        for z, h in words:
            for x, t in choices:
                if ((x ^ z) & ~fixed).bit_count() <= q:
                    assert (x ^ z) & ~fixed == 0 and dot(ans, h) == t
        # Check actual local completions for every assignment on every small set.
        pool = [u for u in range(1 << n) if u & fixed == 0 and
                all(dot(u, x) == (ans >> i) & 1 for i, x in enumerate(probes))]
        for block in local:
            good = [u for u in pool if all(dot(u, x) == t for x, t in block)]
            for mask in supports(n, q):
                assert len({u & mask for u in good}) == 1 << (mask & ~fixed).bit_count()
                tables += 1
        cases += 1
    return cases, tables, largest


def main():
    # A single inconsistent dependence, four rows. All proper sums have weight four.
    a, b, c = (sum(1 << (i - 1) for i in range(1, 8) if i & k) for k in (1, 2, 4))
    checks = [(a, 0), (b, 0), (c, 0), (a ^ b ^ c, 1)]
    print("two probes", run(7, checks, 2, 1, 1))
    print("two equations", run(7, checks, 0, 2, 3))
    print("two slots", run(9, [(0o770, 0), (0o077, 0), (0o707, 1)], 1, 1, 2))
    # With three probes, their correct answers force the last right side to zero.
    probes = [a, b, c]
    for ans in range(8):
        assert any(all(dot(v, x) != t or
                       any(dot(v, u) != (ans >> i) & 1 for i, u in enumerate(probes))
                       for v in range(128)) for x, t in checks)
    assert 3**8 < 2**13  # (3/4) 2^(1/4) < 2^(-1/8)
    for g in range(20, 33):
        m = 16 * 2**g
        assert (2*m + 1) * 2**g < 2**(m // 1024)
        assert 11*g*g + 4 < m // 1024
        for s in range(g):
            ratio = 1
            for j in range(1, s + 1):
                ratio *= (m-j+1) / (m+j)
            assert ratio > 0.5
    for m in (256, 512, 1024, 2048):
        assert sum(comb(2*m + 1, i) for i in range(m//32+1)) ** 3 < 2**m


if __name__ == "__main__":
    main()
