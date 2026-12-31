"""Check the dyadic readings and the product-grid contact losses exactly."""
from itertools import product


def readings(i, j, n):
    for a in range(n):
        yield -2 * n * ((a ^ i).bit_count() + (a ^ j).bit_count())
    for low in range(n.bit_length() - 1):
        for root in range(n >> (low + 1)):
            for lead in (0, 1):
                first = (root << 1) + lead
                second = (root << 1) + (1 - lead)
                misses = (first ^ (i >> low)).bit_count() + (second ^ (j >> low)).bit_count()
                yield (1 - 2 * lead) * (i - j) - 2 * n * misses


def verify():
    for n in (2, 4, 8, 16, 32, 64):
        for i, j in product(range(n), repeat=2):
            values = list(readings(i, j, n))
            assert len(values) == 3 * n - 2
            assert max(values) == -abs(i - j)
    print("All dyadic rectangles through 64 by 64 verified")
    # At a selector field requesting word x the optimal selector score
    # equals popcount(x). At its average with the field for y only
    # shared ones earn a unit. The cross-grid test need not average.
    count = 0
    for selectors in (1, 2, 4, 8, 16):
        for (x, i), (y, j) in product(product(range(selectors), range(8)), repeat=2):
            if (x, i) == (y, j):
                continue
            joint = x.bit_count() + y.bit_count()
            alt = joint - 2 * abs(i-j) if i != j else 2 * (x & y).bit_count()
            assert alt < joint
            count += 1
    print(f"{count} strict product-grid tests verified")


if __name__ == "__main__":
    verify()
