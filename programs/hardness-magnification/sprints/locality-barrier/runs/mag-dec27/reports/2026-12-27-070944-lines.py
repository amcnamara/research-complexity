"""Finite controls for the monotone exterior argument. No decision oracle."""
from itertools import product


def check(bits, polynomial, width):
    q = 1 << bits

    def mul(a, b):
        out = 0
        while b:
            if b & 1:
                out ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= polynomial
        return out

    def image(a, t):
        return a ^ mul(t, mul(a, a))

    def word(a):
        return sum(x << (i * bits) for i, x in enumerate(a))

    def moves(x):
        # Swap corresponding slots between a word and its bitwise complement.
        return x | (((1 << dimension) - 1) ^ x) << dimension

    def apply(table, mask):
        flip = (table ^ (table >> dimension)) & mask
        return table ^ flip ^ (flip << dimension)

    dimension = bits * width
    marked = set()
    for t in range(1, q):
        one = [image(a, t) for a in range(q)]
        assert all(one.count(x) in (0, 2) for x in range(q))
        marked.update(word(v) for v in product(set(one), repeat=width))
    assert len(marked) * 2**width <= (q - 1) * q**width
    assert 0 in marked and len(marked) < q**width

    points, transitions = 0, 0
    for a in product(range(q), repeat=width):
        if word(a) in marked:
            continue
        line = [word([image(c, t) for c in a]) for t in range(q)]
        assert line[0] == word(a) and len(set(line)) == q
        assert set(line[1:]) <= marked
        points += 1
        for i, j in product(range(q), repeat=2):
            assert apply(moves(line[j]), line[i] ^ line[0]) == moves(line[i ^ j])
            assert (line[i ^ j] in marked) == (i != j)
            transitions += 1
    print(q, width, len(marked), points, transitions)


def order_check():
    # One four-point orbit and one off-orbit block. Bits stand for whole blocks.
    comparisons = 0
    for high, i, j in product(range(2), range(4), range(4)):
        # The four translated copy indices are permuted by XOR with i.
        assert (i ^ j == 0) == (i == j)
        for assignments in product(range(2), repeat=4):
            for other in range(2):
                actual = [1 - high] * 3 + [other]
                carried = [assignments[k ^ i] for k in (1, 2, 3)] + [high]
                assert all((x >= y if high else x <= y)
                           for x, y in zip(carried, actual))
                comparisons += 1
    print("exterior comparisons", comparisons)


if __name__ == "__main__":
    check(2, 0b111, 3)
    check(3, 0b1011, 3)
    order_check()
