"""Finite checks of the binary direct sum, the diagonal cuts and reverse padding."""
from itertools import product


def enabled_sums(columns, mask):
    reached = {0}
    for i, column in enumerate(columns):
        if mask & (1 << i):
            reached |= {y ^ column for y in reached}
    return reached


def direct_sum():
    checked = 0
    for m in (1, 2, 4):
        n = 2
        for a, b, target in product(range(4), repeat=3):
            base = [a, b]
            single = [target in enabled_sums(base, x) for x in range(1 << n)]
            data = [x << (2 * j) for j in range(m) for x in base]
            flags = [target ^ (target << (2 * j)) for j in range(1, m)]
            for x in range(1 << (n * m + m - 1)):
                blocks = [(x >> (n * j)) & 3 for j in range(m)]
                active = (x >> (n * m)) * 2 + 1
                expected = any(single[z] and active & (1 << j)
                               for j, z in enumerate(blocks))
                assert expected == (target in enabled_sums(data + flags, x))
                low = min(z.bit_count() for z in blocks)
                high = max(z.bit_count() for z in blocks)
                assert m * low <= x.bit_count() < m * (high + 1)
                checked += 1
    return checked


def diagonal():
    checked = equalities = 0
    for m in (1, 2, 4):
        for seq in product(range(m), repeat=2*m):
            yes, no = seq[::2], seq[1::2]
            if any(no[i] > yes[i+1] for i in range(m-1)):
                continue
            gain = sum(int(yes[i] >= i) - int(no[i] > i) for i in range(m))
            assert gain >= 1
            checked += 1
            equalities += (gain == 1)
    return checked, equalities


def padding():
    checked = 0
    for n in range(1, 30):
        for d in range(1, n+2):
            for m in (1, 2, 4, 8, 16):
                for u in range(n+1):
                    for weight in range(u, min(n+1, u+m*d)):
                        j = (weight-u)//d
                        new = weight + (m-1-j)*d
                        assert 0 <= j < m
                        assert u+(m-1)*d <= new < u+m*d
                        assert new <= n+(m-1)*d
                        checked += 1
    return checked


if __name__ == "__main__":
    print("direct", direct_sum(), "diagonal and tight", diagonal(), "padding", padding())
