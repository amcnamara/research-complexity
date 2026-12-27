"""Finite checks for the supervisor's complementary-pair bound. Run with python3 -B."""
from itertools import combinations, product
from math import comb


def carry(bits, k):
    """Return the bit of weight k and the number of binary conjunctions."""
    bits = list(bits)
    gates = 0
    while k > 1:
        assert len(bits) == 2 * k
        higher = []
        while len(bits) >= 3:
            x, y, z = bits.pop(), bits.pop(), bits.pop()
            higher.append(x ^ ((x ^ y) & (x ^ z)))
            bits.append(x ^ y ^ z)
            gates += 1
        higher.append(bits[0] & bits[1])
        gates += 1
        bits = higher
        k //= 2
    return bits[0] ^ bits[1], gates


def multiply(a, b):
    out = set()
    for x in a:
        for y in b:
            out.symmetric_difference_update((x | y,))
    return out


def derivative(p, cut):
    return {x ^ cut for x in p if x & cut == cut}


def layer(n, k):
    return [sum(1 << i for i in a) for a in combinations(range(n), k)]


def check():
    words = 0
    for k in (1, 2, 4, 8):
        for x in product((0, 1), repeat=2*k):
            assert carry(x, k) == (comb(sum(x), k) % 2, 2*k-2)
            words += 1
    for k in range(1, 129):
        assert comb(2*k-1, k-1) % 2 == (k & (k-1) == 0)
    print("carry words", words)

    families = 0
    for k in (1, 2, 3):
        mons = layer(2*k, k)
        full = (1 << (2*k)) - 1
        # All families at k <= 2. At k = 3 also include the dense even control.
        end = 1 << len(mons)
        cases = range(end) if k <= 2 else [*range(0, end, 257), end - 1]
        for mask in cases:
            top = {m for i, m in enumerate(mons) if mask >> i & 1}
            pairs = sum(full ^ m in top for m in top) // 2
            f = top | set(range(k))
            for i in range(2*k):
                bit = 1 << i
                got = multiply(f, derivative(f, bit))
                assert ((full ^ bit) in got) == (pairs % 2 == 1)
            families += 1
    print("families", families)

    # Two blocks of sizes four and eight, with one extra variable.
    f = {a | (b << 4) | (1 << 12) for a in layer(4, 2) for b in layer(8, 4)}
    f.update(x for x in range(1 << 13) if x.bit_count() < 7 and x % 13 == 0)
    for i, j in product(range(4), range(4, 12)):
        cut = (1 << i) | (1 << j) | (1 << 12)
        got = multiply(f, derivative(f, cut))
        assert ((1 << 13)-1) ^ (1 << i) ^ (1 << j) in got
    print("mixed block checks", 32)


if __name__ == "__main__":
    check()
