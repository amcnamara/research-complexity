"""Finite checks for batch.md. Test the schedule on labels, not a RAM time bound."""

from collections import Counter
from itertools import product
from random import Random


def bit(j, i):
    """Index zero is the most significant wire."""
    return 1 << (j - i - 1)


def linear(matrix, x):
    out = 0
    for row in matrix:
        out = 2 * out + ((row & x).bit_count() & 1)
    return out


def transpose(matrix):
    j = len(matrix)
    return [linear(matrix, bit(j, i)) for i in range(j)]


def reduce_axis(matrix, pivot, chosen, ops, columns=False):
    """Sweep a pivot down and back. Column operations act transposed on indices."""
    j = len(matrix)

    def swap(i):
        matrix[i], matrix[i + 1] = matrix[i + 1], matrix[i]
        ops.append(('swap', i))

    for i in range(chosen - 1, pivot - 1, -1):
        swap(i)
    for i in range(pivot, j - 1):
        if matrix[i + 1] & bit(j, pivot):
            matrix[i + 1] ^= matrix[i]
            ops.append(('up' if columns else 'down', i))
        swap(i)
    for i in range(j - 2, pivot - 1, -1):
        swap(i)


def schedule(matrix):
    j = len(matrix)
    rows, cols = [], []
    work = list(matrix)
    rank = 0
    for p in range(j):
        nz = next(((r, c) for r in range(p, j) for c in range(p, j)
                   if work[r] & bit(j, c)), None)
        if nz is None:
            break
        r, c = nz
        # Bring the chosen column to p before clearing the column.
        temp = transpose(work)
        for i in range(c - 1, p - 1, -1):
            temp[i], temp[i + 1] = temp[i + 1], temp[i]
            cols.append(('swap', i))
        work = transpose(temp)
        reduce_axis(work, p, r, rows)
        temp = transpose(work)
        reduce_axis(temp, p, p, cols, columns=True)
        work = transpose(temp)
        rank += 1
        assert work[:rank] == [bit(j, i) for i in range(rank)]
        assert all(v < 1 << (j - rank) for v in work[rank:])
    assert not any(work[rank:])
    return rows + [('zero', i) for i in range(rank, j)] + cols[::-1]


# At one block, list the subblocks read from the old track in new output order.
READ = {'zero': (0, 0), 'neg': (1, 0), 'swap': (0, 2, 1, 3),
        'up': (0, 3, 2, 1), 'down': (0, 1, 3, 2)}


def apply(labels, ops):
    for gate, depth in ops:
        size = len(labels) >> depth
        source = READ[gate]
        width = size // len(source)
        assert width >= 1
        new = []
        for start in range(0, len(labels), size):
            for k in source:
                i = start + k * width
                new.extend(labels[i:i + width])
        labels = new
    return labels


def audit(matrix, offset):
    j = len(matrix)
    q = 1 << j
    ops = [('neg', i) for i in range(j) if offset & bit(j, i)] + schedule(matrix)
    result = apply(list(range(q)), ops)
    assert result == [linear(matrix, w) ^ offset for w in range(q)]
    mult = Counter(i for _, i in ops)
    assert all(c <= 10 * (i + 1) for i, c in mult.items())
    price = sum((q * q) >> i for _, i in ops)
    assert price <= 40 * q * q
    return len(set(result)), price / (q * q)


def main():
    rng = Random(6027)
    tested = singular = 0
    largest = 0
    for j in range(1, 5):
        for rows in product(range(1 << j), repeat=j):
            images, price = audit(rows, rng.randrange(1 << j))
            tested += 1
            singular += images < 1 << j
            largest = max(largest, price)
    print('all linear parts through four bits, one offset each', tested, 'singular', singular)
    extra = 0
    for j in range(5, 12):
        for _ in range(32):
            rows = [rng.randrange(1 << j) for _ in range(j)]
            _, price = audit(rows, rng.randrange(1 << j))
            largest = max(largest, price)
            extra += 1
    print('larger samples', extra, 'maximum normalized block charge', largest)


if __name__ == '__main__':
    main()
