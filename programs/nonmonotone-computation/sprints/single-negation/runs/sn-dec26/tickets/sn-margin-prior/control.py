"""Finite checks of the structural table example. Only Python standard library."""
from collections import Counter
from itertools import product

# Four logical variables, two wires each. The bits of each Python integer
# represent values on all 256 simultaneous evaluations of a positive DAG.
WORDS = range(256)
FULL = (1 << len(WORDS)) - 1
INPUT = [sum(1 << x for x in WORDS if x >> j & 1) for j in range(8)]


def mask(raw, start, length):
    return [(raw >> (2 * j)) & 3 for j in range(start, start + length)]


def valid_address(pairs):
    return sum((p == 2) << j for j, p in enumerate(pairs))


def flags(start, table):
    """Both outcomes of a two-bit positive lookup. Split after one bit."""
    x, y, z, w = INPUT[2 * start:2 * start + 4]
    subsets = [0, z, w, z | w]
    def output(bits):
        even = (bits & 1) + ((bits & 4) >> 1)
        odd = ((bits & 2) >> 1) + ((bits & 8) >> 2)
        return (x & subsets[even]) | (y & subsets[odd])
    return output(table), output(15 - table)


def positive_gates():
    high = 0
    complete = FULL
    for j in range(4):
        x, y = INPUT[2 * j:2 * j + 2]
        high |= x & y
        complete &= x | y
    rows = Counter()
    for left, right in product(range(16), repeat=2):
        yes, no = flags(0, left)
        agree, disagree = flags(2, right)
        output = high | (complete & ((yes & agree) | (no & disagree)))
        for raw in WORDS:
            pairs = mask(raw, 0, 4)
            i, j = valid_address(pairs[:2]), valid_address(pairs[2:])
            expected = 3 in pairs or (0 not in pairs and
                        (left >> i & 1) == (right >> j & 1))
            value = (output >> raw) & 1
            assert value == expected
            rows['evaluations'] += 1
            for b in range(8):
                if not raw >> b & 1:
                    assert value <= ((output >> (raw | 1 << b)) & 1)
                    rows['edges'] += 1
    return rows


def comparisons():
    # Here the family of columns consists of ALL 16 signs on 4 rows.
    # The asymptotic proof needs a different choice for linear support.
    def sign(bits, i):
        return 2 * (bits >> i & 1) - 1
    law = range(16)
    def vote(column, f):
        return 1 if sum(sign(column, i) * sign(f, i) for i in range(4)) >= 0 else -1
    accepts = {}
    for f, i in product(range(16), range(4)):
        yes = sum(1 << a for a in law if sign(a, i) == vote(a, f))
        assert (2 * yes.bit_count() - 16) * sign(f, i) == 6
        accepts[f, i] = yes

    # Use multiplicities of distinct winner and loser masks to check all
    # cross pairs in every 4 x 4 target without repeating identical checks.
    rows = Counter()
    for columns in product(range(16), repeat=4):
        wins, losses = Counter(), Counter()
        for f in columns:
            for i in range(4):
                group = wins if sign(f, i) == 1 else losses
                group[accepts[f, i]] += 1
        rows['tables'] += 1
        for high, u in wins.items():
            for low, v in losses.items():
                a = (high & ~low).bit_count()
                b = (low & ~high).bit_count()
                assert a - b == 6
                # delta = 3/16, extra penalty = delta, margin at least delta.
                assert 16 * a - 19 * b >= 16 * 3
                rows['pairs'] += u * v
                rows['reversed'] += (b > 0) * u * v
    return rows


if __name__ == '__main__':
    counts = positive_gates() + comparisons()
    assert counts['evaluations'] == 256 ** 2
    assert counts['edges'] == 256 * 8 * 128
    assert counts['tables'] == 2 ** 16
    assert counts['pairs'] == 16 * 15 * 2 ** 14
    assert counts['reversed']
    print(dict(counts))
