"""All permutations of two fair observation bits. Exact bit entropies."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

words = tuple(product(range(2), repeat=2))


def entropy(rows, columns):
    count = Counter(tuple(r[i] for i in columns) for r in rows)
    assert all(v & (v-1) == 0 for v in count.values())
    return sum(F(v, len(rows))*((len(rows)//v).bit_length()-1) for v in count.values())


def test(perm, reveal_parity):
    table = dict(zip(words, perm))
    rows = [
        (*x, *y, *table[y], (x[0]^x[1]) if reveal_parity else 0)
        for x, y in product(words, repeat=2)]
    given = (2, 3, 6)
    tc = sum(entropy(rows, given+(i,)) for i in range(2))
    tc -= entropy(rows, given)+entropy(rows, given+(0, 1))
    assert tc == int(reveal_parity)
    other = mismatch = 0
    for i in range(2):
        a = (0, 1, 6)
        b = a+(3-i,)
        other += entropy(rows, a+(4+i,))-entropy(rows, a)
        other -= entropy(rows, b+(4+i,))-entropy(rows, b)
        mismatch += sum(F(table[y][i] != table[y2][i], 8)
                        for y, y2 in product(words, repeat=2) if y[i] == y2[i])
    assert not mismatch or 0 <= other <= 2
    assert mismatch or not other
    for x in words:
        assert {r[4:6] for r in rows if r[:2] == x} == set(words)
    return tc, other, mismatch


if __name__ == "__main__":
    tests = Counter(test(p, s) for p, s in product(permutations(words), (False, True)))
    assert tests[0, 2, 1] and tests[1, 0, 0] and tests[0, 0, F(1, 2)]
    print("Exact protocols:", sum(tests.values()))
    print("Different triples:", len(tests))
