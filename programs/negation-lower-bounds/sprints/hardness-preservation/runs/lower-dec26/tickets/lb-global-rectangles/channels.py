"""Small exact controls for the four-letter channel comparison."""
from itertools import product


def check():
    tuples = list(product(range(4), repeat=4))
    count = 0
    for f, g in product(tuples, repeat=2):
        # Functions are pointwise squares. Clear denominator 256.
        left = sum(f)**2 * sum(g)**2
        right = (8 * sum(x*x*y*y for x, y in zip(f, g))
                 + 14 * sum(x*x for x in f) * sum(y*y for y in g))
        assert left <= right
        count += 1
    return count


def moments():
    checks = 0
    for f in product(range(-3, 4), repeat=4):
        mu = sum(f)  # four times the mean
        centered = [4*x - mu for x in f]
        erasure = [0]*252 + centered
        noisy = centered*64  # divide these by 8
        for j in (1, 2):
            assert sum((8*v)**j for v in erasure) == sum(v**j for v in noisy)
        # Both operators, divided by 3/4 on centered functions.
        # In the original normalization each output is scaled by 24.
        for sample, factor in [(erasure, 8), (noisy, 1)]:
            lhs = sum((6*mu + factor*v)**4 for v in sample)
            assert lhs <= 256*24**4*sum(x*x for x in f)**2//16
            checks += 1
    return checks


def two_letters():
    # For every subset of the 4-by-4 square test the reverse bound with
    # its indicator against the minimizing indicator at each fixed density.
    kernel = [[7+4*(i == j) for j in range(4)] for i in range(4)]
    mat = [[kernel[i][a]*kernel[j][b] for a, b in product(range(4), repeat=2)]
           for i, j in product(range(4), repeat=2)]
    count = 0
    for mask in range(1 << 16):
        score = [0]*16
        for i, row in enumerate(mat):
            if (mask >> i) & 1:
                score = [x+y for x, y in zip(score, row)]
        total = 0
        for k, v in enumerate(sorted(score), 1):
            total += v
            assert 4*total >= (mask.bit_count()*k)**2
            count += 1
    return count


if __name__ == "__main__":
    print("reverse pairs, fourth moments, two-letter minima:",
          check(), moments(), two_letters())
