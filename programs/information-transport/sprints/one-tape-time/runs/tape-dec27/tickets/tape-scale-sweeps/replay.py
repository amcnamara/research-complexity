"""Finite tests of the column identities, masking and ownership of appends.

This is a bit-position replay, with the arithmetic done at the Python level.
No circuit membership test, oracle implementation or timing inference.
"""

from fractions import Fraction
from functools import cache, reduce
from math import ceil
from operator import xor


def add(values):
    return reduce(xor, values, 0)


@cache
def tower(b):
    """Product table, distinguished trace-one element in the stated basis."""
    if b == 1:
        return ((0, 0), (0, 1)), 1
    h = b // 2
    small, c = tower(h)
    mask = (1 << h) - 1

    def entry(x, y):
        a, u = x & mask, x >> h
        z, w = y & mask, y >> h
        uw = small[u][w]
        lo = small[a][z] ^ small[c][uw]
        hi = small[a][w] ^ small[u][z] ^ uw
        return lo | (hi << h)

    values = range(1 << b)
    return tuple(tuple(entry(x, y) for y in values) for x in values), c << h


def powers(product, n):
    out = []
    for x in range(len(product)):
        row = [1]
        for _ in range(n):
            row.append(product[row[-1]][x])
        out.append(row)
    return out


def columns(y, v, table, pw):
    return [[add(table[y[x]][pw[x][l]] for x in range(u, u + v))
             for u in range(0, len(y), v)] for l in range(v)]


def subspace_coefficients(v, table, pw):
    # D_(i+1) = D_i^2 + D_i(2^i) D_i in the low-coordinate basis.
    d = [1]
    while len(d) < v.bit_length():
        e = 1 << (len(d) - 1)
        a = add(table[c][pw[e][1 << i]] for i, c in enumerate(d))
        d = [x ^ y for x, y in zip([0] + [table[c][c] for c in d],
                                     [table[a][c] for c in d] + [0])]
    assert d[0]
    return d


def verify_small():
    # Check a basis of all donor polynomials, including the constant term.
    b = 4
    table, _ = tower(b)
    size = 1 << b
    pw = powers(table, size)
    assert all(pw[x][size - 1] == 1 for x in range(1, size))
    checks = 0
    for v in (1, 2, 4, 8):
        d = subspace_coefficients(v, table, pw)
        nodes = [add(table[c][pw[u][1 << i]] for i, c in enumerate(d))
                 for u in range(0, size, v)]
        assert len(nodes) == len(set(nodes))
        for j0 in range(1, size - v + 1):
            m = ceil(Fraction(j0, v)) + 1
            sample = nodes[:m]
            # Lagrange cardinal values on all nodes for the first m samples.
            lut = []
            for a in sample:
                row = []
                for z in nodes:
                    y = 1
                    for t in sample:
                        if a != t:
                            y = table[table[y][z ^ t]][pw[a ^ t][size - 2]]
                    row.append(y)
                lut.append(row)
            for exponent in range(j0):
                y = [pw[x][exponent] for x in range(size)]
                for col in columns(y, v, table, pw):
                    for i, value in enumerate(col):
                        assert value == add(table[col[k]][lut[k][i]] for k in range(m))
                        checks += 1
    return checks


def weights(x, v, d, table, pw):
    inv = pw[d[0]][len(table) - 2]
    return [table[inv][add(table[c][pw[x][(1 << i) - 1 - l]]
                           for i, c in enumerate(d) if (1 << i) > l)]
            for l in range(v)]


def dot(x, mask):
    return (x & mask).bit_count() % 2


def replay(v, maskbits):
    b, j0 = 8, 96
    table, _ = tower(b)
    size = 1 << b
    pw = powers(table, size)
    assert b <= 6 * maskbits
    d = subspace_coefficients(v, table, pw)
    assert all(pw[x][size - 1] == 1 for x in range(1, size))
    # Test the cardinal identity at every pair inside each group.
    theta = [weights(x, v, d, table, pw) for x in range(size)]
    for x in range(size):
        for z in range(x // v * v, x // v * v + v):
            assert add(table[t][pw[z][l]] for l, t in enumerate(theta[x])) == int(x == z)

    # Unrestricted received rows, chosen deterministically. No donor promise.
    y = [((x * x + 17 * x + 93) ^ (x >> 3)) % size for x in range(size)]
    cols = columns(y, v, table, pw)
    chunk = 1 << maskbits
    width = 8 * chunk
    total = size * b
    k = j0 * b // 4
    words = []
    sites = []
    buffer = [0]  # already pending at the cut
    for l in range(v):
        old = []
        for group, w in enumerate(cols[l]):
            last = (group + 1) * v * b - 1
            for i in range(8):
                for a in range(chunk):
                    bit = dot(w, a << (maskbits * i)) if i < 6 else 0
                    if (l, group, i, a) == (0, 0, 0, 0):
                        assert buffer == [bit]
                        old.append(None)
                    else:
                        old.append(last)
                        buffer.append(bit)
        assert len(buffer) == len(old) == width * size // v
        words.append(tuple(buffer))
        sites.append(old)
        buffer.clear()

    # Read each lane back from six actual positions per column.
    reads = 0
    for x in range(size):
        for lane in range(b):
            bit = 0
            for l, t in enumerate(theta[x]):
                mask = sum(((table[t][1 << j] >> lane) & 1) << j for j in range(b))
                for i in range(6):
                    a = (mask >> (i * maskbits)) % chunk
                    bit ^= words[l][x // v * width + i * chunk + a]
                    reads += 1
            assert bit == (y[x] >> lane) & 1

    # Rebuild packet ownership from the initial one-cell-per-bit copy.
    shifts = appends = 0
    for g in (2, 3, 4, 6):
        slab = k // (16 * g)
        for shift in range(slab):
            shifts += 1
            packet, held = 0, 0
            owners = []
            for pos in range(total):
                owners.append(packet)
                held += 1
                if (pos + shift + 1) % slab == 0 and held >= k:
                    packet += 1
                    held = 0
            groups = [owners[(i + 1) * b * v - 1] for i in range(size // v)]
            assert len(set(groups)) >= packet
            assert max(groups.count(p) for p in set(groups)) <= j0 // v
            for l, old in enumerate(sites):
                seen = set()
                for pos, cell in enumerate(old):
                    if cell is None:
                        assert l == pos == 0
                        continue
                    appends += 1
                    group, offset = divmod(pos, width)
                    assert owners[cell] == groups[group]
                    i, a = divmod(offset, chunk)
                    if a.bit_count() == 1 and i < 6:
                        lane = i * maskbits + a.bit_length() - 1
                        if lane < b:
                            assert words[l][pos] == (cols[l][group] >> lane) & 1
                            seen.add((group, lane))
                assert len(seen) == total // v
    return reads, shifts, appends


def check_powers():
    for j in range(1, 257):
        sigma = Fraction(1, 2 * j + 2)
        nu = Fraction(1, j + 2)
        alpha = (j + 2) * sigma
        mu = 1 - sigma / 2
        rho = mu - sigma
        assert Fraction(1, 2) < mu < 1 and 0 < nu < mu
        assert alpha * nu == sigma and alpha + j * sigma == 1
        assert 2 * mu - (1 + rho) == sigma / 2 > 0
        assert alpha - (1 - rho) >= Fraction(3, 8)
        c0 = (2 * j + 1).bit_length() - 4
        base = Fraction(2) ** c0
        assert Fraction(1, 16) <= sigma * base < Fraction(1, 8)
        assert (sigma * base * 512) >= 32
        assert Fraction(1, 3) <= 64 * base * sigma
        assert min(Fraction(1, 3), 4 * sigma) / (192 * Fraction(1, 16) * sigma) <= Fraction(1, 3)
        assert (Fraction(1, 4) <= 4 * sigma) == (j <= 7)
    return j


if __name__ == "__main__":
    print("monomial positions", verify_small())
    cases = [replay(v, d) for v in (2, 4, 8, 16) for d in (2, 3)]
    print("mask reads, shifts, append owners", tuple(map(sum, zip(*cases))))
    print("degrees", check_powers())
