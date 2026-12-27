"""Determinants, Boolean top coefficients and carry counts. No circuit synthesis."""
from itertools import combinations
from math import comb
from random import Random


def pairing(x, y):
    return ((x & y).bit_count() + x.bit_count() * y.bit_count()) & 1


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def gram(columns):
    return [sum(pairing(x, y) << i for i, x in enumerate(columns)) for y in columns]


def subsets(columns, offset):
    values = [offset]
    for x in columns:
        values += [v ^ x for v in values]
    return values


def mobius(values, dim):
    for bit in range(dim):
        step = 1 << bit
        for start in range(step, 1 << dim, 2 * step):
            for i in range(start, start + step):
                values[i] ^= values[i - step]


def hyperplanes(n, rng):
    # Draw all coefficients below order four independently. Take both
    # translates of every hyperplane, using the last pivot for the basis.
    base = [rng.randrange(2) if mask.bit_count() < 4 else int(mask.bit_count() == 4)
            for mask in range(1 << n)]
    mobius(base, n)
    quads = [(i, j, k, l, (1 << i) | (1 << j) | (1 << k) | (1 << l))
             for i, j, k, l in combinations(range(n - 1), 4)]
    counts = {}
    for normal in range(1, 1 << n):
        pivot = normal.bit_length() - 1
        cols = [(1 << i) ^ (((normal >> i) & 1) << pivot)
                for i in range(n) if i != pivot]
        g = gram(cols)
        r = rank(g)
        counts[r] = counts.get(r, 0) + 1
        assert r == (n-2 if n % 2 == 0 else n-3+2*(normal.bit_count() % 2))
        table = [[(row >> i) & 1 for i in range(n-1)] for row in g]
        for shift in [0, 1 << pivot]:
            anf = [base[x] for x in subsets(cols, shift)]
            mobius(anf, n-1)
            assert not any(bit and m.bit_count() > 4 for m, bit in enumerate(anf))
            for i, j, k, l, mask in quads:
                predicted = ((table[i][j] & table[k][l]) ^
                             (table[i][k] & table[j][l]) ^
                             (table[i][l] & table[j][k]))
                assert anf[mask] == predicted
    print("arity, rank histogram, quartic coefficients", n, counts,
          2 * len(quads) * sum(counts.values()))


def rectangular(rng):
    seen = full = 0
    for n, k, trials in [(2, 4, 30), (9, 2, 100), (10, 4, 160),
                         (12, 6, 160), (18, 8, 140), (35, 16, 6)]:
        for t in range(trials):
            cols = [rng.getrandbits(n) for _ in range(k)]
            if t % 5 == 0:
                cols[-1] = cols[0]
            if t % 5 == 1:
                cols[-1] = 0
            terms = [sum(1 << a for a in rng.sample(range(n), rng.randrange(min(n+1, k))))
                     for _ in range(7)]
            bit = 0
            for x in subsets(cols, rng.getrandbits(n)):
                bit ^= (comb(x.bit_count(), k) + sum(x & a == a for a in terms)) % 2
            assert bit == int(rank(gram(cols)) == k)
            seen += 1
            full += bit
    assert 0 < full < seen
    # Even degree is essential here, and power of two is essential
    # for the odd central complementary-pair count.
    assert rank(gram([1, 2, 4])) == 2 and comb(3, 3) == 1
    assert comb(11, 5) % 2 == 0
    print("rectangular tests, nonzero coefficients", seen, full)


def carry_price():
    counts = 0
    for s in range(1, 12):
        k = 1 << s
        assert comb(2*k-1, k-1) % 2 == 1
        for n in range(2*k, 2*k+64):
            r = n-2*k
            price = sum(n >> j for j in range(1, s+1))
            low = n//2 + k-2
            # Boyar--Peralta Corollary 3, with s+1 low output bits.
            gamma = n % (2*k)
            assert price == (n-gamma)//k * (k-1) + gamma - gamma.bit_count()
            assert price-low == sum(r >> j for j in range(2, s+1))
            assert (price == low) == (k == 2 or r < 4)
            if r == 4 and k >= 4:
                assert price-low == 1
            assert n - n.bit_count() > price
            counts += 1
    print("carry comparisons", counts)


if __name__ == "__main__":
    random = Random(27122026)
    for arity in (10, 11):
        hyperplanes(arity, random)
    rectangular(random)
    carry_price()
