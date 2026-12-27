"""Finite tests of first differences, joint column selection and product reuse."""
from itertools import product
from functools import reduce
from operator import xor

LABELS = tuple(product(range(3), repeat=2))
KEYS = tuple((1 << i) | (8 << j) | 64 for i, j in LABELS)
# Three-site nonterminal settings: two independent three-bit interiors
# and an unrelated single-bit table. Four terminal bits give d = 7.
FULL = 127
BLOCKS = (7, 56, 64)
# On the empty run, a repeated test, an empty test and nonzero baselines.
ASK = (0b000000111, 0b000000111, 0, 0b000111001, 0b111001100)
ZERO = (1, 0, 1, 1, 0)


def parity(seq):
    return reduce(xor, seq, 0)


def has(x, s):
    return int(x & s == s)


def allowed(x):
    return all((x & block).bit_count() <= 1 for block in BLOCKS)


def pool():
    # Nonempty interior supports, cap one, total excess through one.
    raw = [FULL] + [FULL ^ (block ^ (1 << i))
                    for block in BLOCKS[:2] for i in range(6) if block >> i & 1]
    # Blanking masks, including the site outside both paths.
    masks = [sum(b for b, keep in zip(BLOCKS, flags) if keep)
             for flags in product(range(2), repeat=3)]
    points = set()
    for x, mask in product(raw, masks):
        points ^= {x & mask}
    for s in range(128):
        if s in KEYS or (s.bit_count() <= 4 and not allowed(s)):
            assert parity(has(x, s) for x in points) == int(s in KEYS)
    # Two overweight tables, missing the last site. Degree four fits
    # after terminal summation. Omitting blanking retains this error.
    assert parity(has(x, 27) for x in raw) == 1
    assert parity(has(x, 27) for x in points) == 0
    # A double support with the other tables present survives dense alone.
    assert has(FULL, 75) and not parity(has(x, 75) for x in points)
    return points


def observation(j, witnesses):
    # A nonlinear extension, invisible on zero or one witness.
    extra = int(has(witnesses, 3))
    return ZERO[j] ^ ((witnesses & ASK[j]).bit_count() % 2) ^ extra


def check_columns():
    points = pool()
    first = [next(j for j in range(len(ASK))
                  if observation(j, 1 << c) != ZERO[j]) for c in range(9)]
    assert [first.count(j) for j in range(5)] == [3, 0, 0, 3, 3]
    # The polynomial on this path test uses all four terminal bits
    # in each nonconstant term. Maximum total degree is eight.
    reached = corrupted = old = 0
    columns = [0] * 9
    for j, a, c in product(range(5), range(9), range(9)):
        filtered = 0
        for x in range(128):
            witness = int(a == c) * has(x, KEYS[c])
            # Old singleton diagonals may give the wrong answer.
            chosen = (ASK[j] >> c & 1) if first[c] >= j else 1
            error = has(x, 27) ^ (((a + c + j) % 2) * has(x, 75))
            change = (chosen * witness) ^ error
            summed = 0
            for flags in range(16):
                active = int(flags == 15)
                answer = ZERO[j] ^ (active * change)
                summed ^= answer
                if allowed(x):
                    actual = (active * witness) << c
                    before = all(observation(i, actual) == ZERO[i] for i in range(j))
                    assert before == (not actual or first[c] >= j)
                    if before:
                        reached += 1
                        assert answer == observation(j, actual)
                    elif answer != observation(j, actual):
                        corrupted += 1
            assert summed == change
            if x in points:
                filtered ^= summed
        if a != c:
            assert not filtered
        elif first[c] < j:
            old += filtered
        if j == first[c]:
            columns[c] |= filtered << a
    assert corrupted and old
    assert columns == [1 << j for j in range(9)]
    print("reached, wrong after departure, surviving old entries, pivots",
          reached, corrupted, old, len(columns))
    print("pool after cancellations", len(points))


def individual_weights():
    points = (0b110, 0b011)
    responses = {parity(x for i, x in enumerate(points) if w >> i & 1)
                 for w in range(4)}
    assert all(any(has(x, 1 << b) for x in responses) for b in range(3))
    assert 7 not in responses and not any(has(x, 7) for x in points)
    print("individual recovery only", sorted(responses))


def multiply(x, y):
    # F4 in the basis 1,t with t^2 = 1+t.
    return (x if y & 1 else 0) ^ ((0, 2, 3, 1)[x] if y & 2 else 0)


def read(z, f):
    return (z & f).bit_count() % 2


def shared():
    checks = 0
    for a, b, c, d in product(range(4), repeat=4):
        u, v = a ^ b, c ^ d
        for f in range(4):
            brute = parity(read(multiply(s, t), f)
                           for s, t in product((a, b), (c, d)))
            factored = parity((u >> i & 1) * read(multiply(1 << i, v), f)
                              for i in range(2))
            assert brute == read(multiply(u, v), f) == factored
            checks += 1
    # A nonlinear readout of the same single product has binary rank 3.
    rows = [sum((multiply(x, y) == 1) << (y - 1) for y in (1, 2, 3))
            for x in (1, 2, 3)]
    assert sorted(rows) == [1, 2, 4]
    print("F4 terminal sums and common linear coordinates", checks)
    print("nonlinear readout rows as bitsets", rows)


if __name__ == "__main__":
    check_columns()
    individual_weights()
    shared()
