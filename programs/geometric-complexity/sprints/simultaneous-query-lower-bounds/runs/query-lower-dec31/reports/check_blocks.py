"""Reproduce the startup controls for a *fixed* space of additive vector functions."""
from fractions import Fraction
from itertools import product


def check(widths, outputs):
    sizes = [2**w for w in widths]
    assert sizes[0] == max(sizes)
    # All indicators on the first block. Omit pattern zero elsewhere.
    labels = [(b, p, k) for b, size in enumerate(sizes)
              for p in range(int(b > 0), size) for k in range(outputs)]
    dim = outputs * (1 + sum(n - 1 for n in sizes))
    assert len(labels) == dim
    # For each output, a word with the other blocks zero isolates each
    # first-block coefficient. Subtract the all-zero row on other blocks.
    def row(x, k):
        return [int(k == j and x[b] == p) for b, p, j in labels]

    for i, (b, p, k) in enumerate(labels):
        x = [0] * len(sizes)
        x[b] = p
        v = row(x, k)
        if b:
            v = [a - z for a, z in zip(v, row([0] * len(sizes), k))]
        assert v == [int(t == i) for t in range(dim)]

    sparse = dense = words = 0
    for x in product(*(range(n) for n in sizes)):
        # Sum over the outputs to detect nonzero vectors here, since
        # all entries in these two particular bases are nonnegative.
        values = [int(x[b] == p) for b, p, _ in labels]
        s = sum(values)
        sparse += s
        # Dense matrix I + 11^T, inverted using I - 11^T/(dim+1).
        mixed = [z + s for z in values]
        shift = Fraction(sum(mixed), dim + 1)
        assert [z - shift for z in mixed] == values
        dense += sum(z != 0 for z in mixed)
        words += 1

    predicted = outputs * (1 + sum(Fraction(n - 1, n) for n in sizes[1:]))
    assert Fraction(sparse, words) == predicted
    assert dense == dim * words
    print(widths, outputs, words, predicted, dim)


if __name__ == "__main__":
    for u in (2, 4, 5, 7, 8, 9, 10):
        h = u.bit_length() - 1
        blocks, tail = divmod(u, h)
        check([h] * blocks + ([tail] if tail else []), u)
    check([4, 3, 2, 1], 3)
