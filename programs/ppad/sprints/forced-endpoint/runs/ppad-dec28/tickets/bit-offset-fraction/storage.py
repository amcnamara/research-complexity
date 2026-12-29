"""Small projection, product-code and print-layout checks for storage.md."""

from collections import Counter
from itertools import combinations, product
from math import comb, prod


def mul(x, y):
    # X^2 + X + 1 over the binary field
    return (x if y & 1 else 0) ^ (((x << 1) ^ (7 if x & 2 else 0)) if y & 2 else 0)


def line(x, y):
    return [x ^ mul(t, y) for t in range(4)]


def transpose(columns, x):
    z = 0
    for i, c in enumerate(columns):
        if x >> i & 1:
            z ^= c
    return z


def test_projections():
    words = []
    for x in range(16):
        symbols = line(x % 4, x // 4)
        words.append([((t & z).bit_count() & 1) for z in symbols for t in range(4)])
    assert min(map(sum, words[1:])) == 6
    columns = [sum(words[1 << t][i] << t for t in range(4)) for i in range(16)]
    assert all([(c & x).bit_count() & 1 for c in columns] == w
               for x, w in enumerate(words))
    # Check each unread span by all nonzero functionals.
    tested = 0
    for d in range(6):
        for read in combinations(range(16), d):
            assert all(any(w[i] for i in range(16) if i not in read) for w in words[1:])
            tested += 1
    # Check the exact conditional fiber counts directly for one adaptive rule.
    seen = Counter()
    for x in range(1 << 16):
        pos, ans = 3, []
        for _ in range(5):
            bit = x >> pos & 1
            ans.append(bit)
            pos += 1 + bit
        seen[tuple(ans), transpose(columns, x)] += 1
    assert len(seen) == 32*16 and set(seen.values()) == {128}
    # Smaller selector example. The logical parity of each pair of variables
    # is obtained by taking parity of all four low address bits.
    p = [z.bit_count() % 2 for z in range(4)]
    for b in range(16):
        assert (p[b % 4] ^ p[b // 4]) == b.bit_count() % 2
    assert all(sum(comb(8*a, i) for i in range(a+1)) < 1 << (7*a) for a in range(1, 50))
    print(tested, "unread spans,", len(seen), "adaptive fibers")


def test_tensor():
    weights = Counter()
    for x, y, z, t in product(range(4), repeat=4):
        before = line(x, y), line(z, t)
        out = [line(a, b) for a, b in zip(*before)]
        weights[sum(c != 0 for r in out for c in r)] += 1
    assert weights[0] == 1 and min(w for w in weights if w) == 9
    print(sum(weights.values()), "two-axis controls, minimum weight", 9)


def test_rom():
    groups, p, width = 8, 4, 11
    rows = [[(i*i + 13*i + j + i*j) >> (j % 5) & 1 for j in range(width)]
            for i in range(groups*p)]
    base = 5 << p
    indices = [[base + sum(rows[g*p+t][b] << t for t in range(p))
                for b in range(width)] for g in range(groups)]
    for i, row in enumerate(rows):
        high, low = divmod(i, p)
        bank = {base+w: (w >> low) & 1 for w in range(1 << p)}
        assert row == [bank[v] for v in indices[high]]
    print(len(rows)*width, "address and output pairs")


def budgets():
    for j in (64, 128, 256, 512, 1024, 2048):
        n = 1 << j
        m, L, u = (1 << (j*k//16) for k in (4, 12, 3))
        a, H, q, p = 16*j, (1 << 16)*m, n*j//(1 << 16), j//8
        assert m*L == n and u**4 == L and H % p == 0 and p & (p-1) == 0
        assert q < n*j//4 and 16*q < m*L*a
        assert H*384*L*a//p == (1 << 16)*384*128*n
        assert prod((L, u)) == 1 << (15*j//16)
        assert 2*(q+1) < 1 << a
    print(6, "parameter sizes checked")


if __name__ == "__main__":
    test_projections()
    test_tensor()
    test_rom()
    budgets()
