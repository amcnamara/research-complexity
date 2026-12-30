"""Adverse checks for the table-direction argument, all prices rational."""
from fractions import Fraction as Q
from itertools import product


def pos(x):
    return max(0, x)


def word_code(row, other):
    # One scalar for a whole two-bit word. Can use the other row in the interior.
    a, b = row
    return 2*a+b+min(a, 1-a, *other)


def recover(s, index):
    return sum(pos(1-abs(s-k)) for k in range(4) if (k >> (1-index)) & 1)


def observe(code, a, z):
    c = 2*recover(code, a)-1
    return pos(z+c)-pos(c)


def test_code():
    # A scalar per label feeds all four directions, counting each label once per
    # direction even when the block is split into two opposite signed reads.
    I = {}
    for a, b, j, part in product(range(2), repeat=4):
        I.setdefault((a, b), set()).add(j)
    assert all(rows == {0, 1} for rows in I.values())
    assert sum(map(len, I.values())) == 2*4
    vectors = list(product((0, Q(1, 4), Q(1, 2), 1), repeat=2))
    binary = set(product((0, 1), repeat=2))
    tests = 0
    for rows in product(vectors, repeat=2):
        for j in range(2):
            if rows[j] not in binary:
                continue
            code = word_code(rows[j], rows[1-j])
            for a, z in product(range(2), (Q(-1), Q(-1, 8), Q(1, 8), Q(1))):
                assert observe(code, a, z) == rows[j][a]*z
                tests += 1
    print("encoded word reads", tests)


def test_overlap():
    # The shared coordinate enters two overlapping table planes. The input x is
    # a nuisance flag, and the other two table coordinates are s and t.
    z, s, t = Q(1, 8), Q(1, 3), Q(-1, 5)
    step = Q(1, 64)

    def terms(x, v):
        r = x-Q(1, 2)
        return s+pos(v+r), t-pos(-v-r), -r

    derivatives = set()
    for x in (0, Q(1, 4), Q(3, 8), Q(1, 2), 1):
        value = terms(x, z)
        assert sum(value) == s+t+z
        for sign in (-1, 1):
            moved = terms(x, z+sign*step)
            d = tuple((a-b)/(sign*step) for a, b in zip(moved, value))
            assert sum(d) == 1
            derivatives.add(d[:2])
    # Distinct, inconsistent lifts would leave background-dependent slopes.
    assert derivatives == {(1, 0), (0, 1)}
    print("overlap derivatives", sorted(tuple(map(int, d)) for d in derivatives))


if __name__ == "__main__":
    test_code()
    test_overlap()
