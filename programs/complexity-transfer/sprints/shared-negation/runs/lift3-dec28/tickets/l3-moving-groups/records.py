"""Finite diagnoses for the changing placements, row sign and record identity."""
from itertools import combinations, permutations, product
from math import prod


def bits(n):
    return product((0, 1), repeat=n)


def cylinders():
    # Each corner sign contains the AND of one coordinate in each pair.
    n = 0
    for h in range(2, 7):
        total = 0
        for pairs in product(list(bits(2)), repeat=h):
            sign = prod(1 - 2 * prod(p[b] for p, b in zip(pairs, z)) for z in bits(h))
            assert sign == 1 - 2 * prod(x ^ y for x, y in pairs)
            total += sign
            n += 1
        assert total == 4**h - 2 * 2**h
    print("box rows", n)


def channels():
    # A full transcript may have arbitrary local lists.
    u = tuple(range(6))
    hash_table = [[(-1)**z[i] for i in u] for z in bits(len(u))]
    signs = {}
    for z in bits(len(u)):
        s = frozenset(i for i, b in zip(u, z) if b)
        signs[s] = [sum(r[i] for i in s) for r in hash_table]
    for s, x in signs.items():
        for t, y in signs.items():
            assert sum(a * b for a, b in zip(x, y)) == len(x) * len(s & t)
    print("full record list pairs", len(signs)**2)


def dialogue():
    # Three receivers in a directed cycle with return. A and C miss
    # different columns even when B sees some of both of their inputs.
    # A sends x to B. B returns x xor y to C. C sends its AND with z to A.
    # Local candidate lists can depend on all nonmissing data.
    n = 0
    for u, v, w in bits(3):
        x, y, z = u ^ v, v & w, w ^ u
        actual = (x, x ^ y, (x ^ y) & z)
        for pref in bits(3):
            first = (pref[0] ^ u, pref[1] ^ w, pref[2] ^ u)
            # The preferred incoming value has assigned mass 1/2,
            # the other has 1/4. The total is allowed to be below one.
            expected = 3 + sum(a != b for a, b in zip(actual, first))
            mass = [0] * 7
            for kx, ky, kz in product((1, 2), repeat=3):
                a, b, c = (f ^ (k - 1) for f, k in zip(first, (kx, ky, kz)))
                total = 0
                for h0, h1, h2 in product(list(bits(2)), repeat=3):
                    # Include local final requirement that A's reply equals u.
                    left = (-1)**(h0[x] + h2[c]) * (c == u)
                    middle = (-1)**(h0[a] + h1[a ^ y])
                    right = (-1)**(h1[b] + h2[b & z])
                    total += left * middle * right
                assert total == 64 * ((a, b, c) == actual and c == u)
                mass[kx + ky + kz] += total
                n += 1
            for t in range(7):
                assert sum(mass[:t + 1]) == 64 * (expected <= t and actual[2] == u)
    print("adaptive length vectors with feedback", n)


def stale_split():
    # Four even cells of three balanced cuts have no complementary pair.
    cells = [z for z in bits(3) if sum(z) % 2 == 0]
    assert not any(all(u != v for u, v in zip(x, y)) for x, y in product(cells, repeat=2))
    assert all(sum(x[i] for x in cells) == 2 for i in range(3))
    sides = list(product(range(3), (0, 1)))
    # Three identical blocks per cell. Every block permits ordered pairs
    # of distinct marked positions. Each side can get a different block.
    blocks = [z for z in cells for _ in range(3)]
    count = 0
    for order in permutations(sides):
        used = set()
        for i, v in order:
            j = next(j for j, z in enumerate(blocks) if j not in used and z[i] == v)
            used.add(j)
        assert len(used) == 6
        count += 1
    print("placements without opposite cells", count)


def exposure():
    # Expose all but h factors in the first tree, the entire second tree.
    # Vary arities and orders. Normalization uses the original bias.
    n = 0
    for r, s in product(range(2, 6), repeat=2):
        parity = lambda x, y: prod(x) ^ prod(y)
        signed = [0, 0]
        for x, y in product(list(bits(r)), list(bits(s))):
            signed[parity(x, y)] += 1
        assert signed[0] - signed[1] == (2**r - 2) * (2**s - 2)
        for h in range(2, r + 1):
            for chosen in combinations(range(r), h):
                total = [0, 0]
                for ext, y in product(list(bits(r - h)), list(bits(s))):
                    for col in bits(h):
                        p, q = iter(col), iter(ext)
                        x = [next(p) if j in chosen else next(q) for j in range(r)]
                        a = parity(x, y)
                        assert a == ((prod(col) if all(ext) else 0) ^ prod(y))
                        total[a] += 1
                        n += 1
                assert total == signed
    print("exposed labels", n)


if __name__ == "__main__":
    cylinders()
    channels()
    dialogue()
    stale_split()
    exposure()
