"""Small exact checks of the odd-prime character count and its saving."""
from itertools import product
from math import comb


def check_modulus(p, exponent, b, m):
    mod = p**exponent
    # Fixed affine pins with nontrivial overlaps and offsets.
    pins = [((5 * j + 3) % (1 << m), j % 2) for j in range(b)]
    words = [tuple(((x & mask).bit_count() + c) % 2 for mask, c in pins)
             for x in range(1 << m)]
    bound = sum(comb(b, d) for d in range(min(b, mod - 1) + 1))
    counts = 0
    for coeff in product(range(mod), repeat=b):
        values = [sum(w * a for w, a in zip(coeff, word)) for word in words]
        for r in set(v % mod for v in values):
            hit = [int(v % mod == r) for v in values]
            shift = (mod - 1 - r) % mod
            assert hit == [comb(v + shift, mod - 1) % p for v in values]
            # Walsh transform over the prime field.
            f = hit[:]
            for j in range(m):
                for i in range(1 << m):
                    if i & (1 << j):
                        continue
                    k = i | (1 << j)
                    f[i], f[k] = (f[i] + f[k]) % p, (f[i] - f[k]) % p
            size = sum(a != 0 for a in f)
            assert size <= bound
            assert sum(hit) * size >= 1 << m
            counts += 1
    print("modulus, pins, variables, tested fibers", mod, b, m, counts)


def packets(mod, width):
    # Each packet contributes zero or exactly 2^(width-1).
    contributions = [sum((x & mask).bit_count() % 2 for mask in range(1, 1 << width))
                     for x in range(1 << width)]
    assert contributions == [0] + [1 << (width - 1)] * ((1 << width) - 1)
    for count in range(mod + 1):
        assert (count * contributions[1] % mod == 0) == (count in (0, mod))
    print("packet cutoff", mod - 1, "width", width)


if __name__ == "__main__":
    check_modulus(3, 1, 6, 5)
    check_modulus(5, 1, 5, 4)
    check_modulus(3, 2, 4, 4)
    for q in (3, 5, 9, 25):
        packets(q, 8)
    # Characteristic two cannot distinguish the two signs.
    assert (1 - (-1)) % 2 == 0
