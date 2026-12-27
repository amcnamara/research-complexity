"""Finite controls for prefix.md. Python 3.12+, standard library only.

The toy resource counts essential variables, not Boolean gates. No minimum
circuit size is computed. The scale checks use explicit sufficient bounds.
"""

from itertools import combinations, product
from math import comb


def layer_test():
    # Verify the two trigger orientations, including the negative update.
    trials = 0
    for d, k in [(3, 1), (4, 2), (5, 3)]:
        indices = [sum(1 << j for j in I) for I in combinations(range(d), k)]
        for fixed_y, v in product((0, 1), repeat=2):
            for choice in range(1 << len(indices)):
                on_layer = []
                for mask in indices:
                    point = mask if not fixed_y else ((1 << d) - 1) ^ mask
                    for y in (0, 1):
                        value = v
                        for j, term in enumerate(indices):
                            if choice >> j & 1:
                                fires = ((y and point & term == term) if not fixed_y
                                         else not (y or point & term))
                                value = (value and not fires) if v else (value or fires)
                        if y == fixed_y:
                            assert value == v
                        else:
                            on_layer.append(int(value != v))
                assert sum(b << j for j, b in enumerate(on_layer)) == choice
                trials += 1
    return trials


def toy_forcing():
    # Five address bits w,z1,z2,x1,x0. Accept any function of at most three.
    # Generate the entire positive family, allowing duplicate descriptions.
    accepted = set()
    for coords in combinations(range(5), 3):
        addresses = [sum(((x >> c) & 1) << j for j, c in enumerate(coords))
                     for x in range(32)]
        for column in range(256):
            accepted.add(sum(((column >> a) & 1) << i for i, a in enumerate(addresses)))
    assert {table & 15 for table in accepted} == set(range(16))

    def rows(suffix):
        return {a for a in range(16) if ((suffix << 4) | a) in accepted}

    # Repeating the zero row is insufficient. An indicator of w=z1=z2=0
    # also accepts with that same exterior.
    assert rows(0) == {0, 15}
    # The following constructs one forcing exterior for every prescribed row.
    for a in range(16):
        old = [a >> x & 1 for x in range(4)]
        count = sum(any(old[x] != old[x ^ delta] for x in range(4)) for delta in (1, 2))

        def half(j):
            x, z1, z2 = j % 4, j >> 3 & 1, j >> 2 & 1
            if count == 0:
                return old[x] ^ (z1 & ((x & 1) ^ (x >> 1)))
            return old[x] ^ z1 ^ (z2 if count == 1 else 0)

        g = sum(half(j) << j for j in range(16))
        assert g & 15 == a
        assert sum(any(half(j) != half(j ^ (1 << t)) for j in range(16))
                   for t in range(4)) == 3
        word = g | (g << 16)
        for cut in range(1, 5):
            assert {w for w in accepted if w >> cut == word >> cut} == {word}
    return len(accepted)


def floor_power(x):
    assert x > 0
    return 1 << (x.bit_length() - 1)


def ceiling_log(x):
    return (x - 1).bit_length()


def scale(n, s, k):
    # All three sample sizes s are powers of two, so u is an exact integer.
    assert s == floor_power(s)
    u = s.bit_length() - 1
    d = n - k - 3
    pins = n + s + 2
    upper = ceiling_log(s + 1) + ceiling_log(pins) + s * ceiling_log(3 * pins**2)
    assert d >= k and s >= k + 4 and comb(d, k) > 2 * upper
    m, r = floor_power(s * u // 64), floor_power(u // 2)
    assert r <= m <= 1 << d and m // r <= s // 16
    # Prefix indicator trees, negations, all low subsets, selection,
    # high zero test and one final AND. The extra 3n+2 bounds all linear terms.
    paid = 4 * (m // r) + 2 * r + (1 << r) + 3 * n + 2
    assert paid < s
    # Upper-bound log2 of (3) using b=2^d, Q=256, G=4.
    radius = m // 4
    log_tail = d + 8 + 2 * ceiling_log(radius) + 2 * radius - m
    assert log_tail < -m // 3
    return d, m, paid, log_tail



def row_test():
    # Two distinct 2-bit rows. All later choices may repeat a row.
    left = ("00", "11")
    right = ("00", "10")
    def tails(pair):
        return {"".join(word) for word in product(pair, repeat=2)}

    assert len(tails(left)) == 4
    assert tails(left) & tails(right) == {"0000"}
    assert len({s[:2] for s in tails(left) if s[-2:] == "11"}) == 2
    print("row control: 4 tails, 1 shared tail, 2 histories before last row")


if __name__ == "__main__":
    row_test()
    print("guarded subsets", layer_test())
    print("toy positive tables", toy_forcing(), "forced rows 16, cuts per row 4")
    for args in [(4096, 4096**2, 3), (256, 2**32, 32), (8192, 2**32, 32)]:
        print("n,s,k", args, "d,m,gate cap,log tail cap", scale(*args))
