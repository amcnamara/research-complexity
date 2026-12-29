"""Exact finite controls on the price-normalized vote. No matrix operations."""

from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt, prod


def thinning():
    checked = discarded = rounded = 0
    for budget, exponent, d in product(range(2, 25), range(5), range(1, 8)):
        w = 2**exponent
        for num in range(1, d + 1):
            p = F(num, d)
            count = ceil(budget * p / w**2)
            keep = budget * p / (w**2 * count)
            assert 0 < keep <= 1
            for mean in (F(0), F(1, 3), F(1)):
                assert count * w * keep * mean == budget * p * mean / w
                checked += 1
                discarded += keep < 1
                rounded += count * w * mean != budget * p * mean / w
    return checked, discarded, rounded


def compact(bits, j, choices):
    length = 2 * 4**j
    out = []
    for i in range(0, len(bits), length):
        group = bits[i:i + length]
        if len(group) % 2:
            group = group + (0,)
        out.extend(sorted(group, reverse=True)[next(choices)::2])
    return tuple(out)


def errors():
    cases = biased = nonzero = 0
    for a, b in product(range(1, 6), range(4)):
        n1 = (a + 1) // 2
        n2 = (n1 + b + 7) // 8
        for arr in product((0, 1), repeat=a + b):
            true = sum(arr[:a]) + 2 * sum(arr[a:])
            err = []
            for coins in product((0, 1), repeat=n1 + n2):
                choices = iter(coins)
                first = compact(arr[:a], 0, choices)
                second = compact(first + arr[a:], 1, choices)
                assert len(first) == n1 and len(second) == (n1 + b + 1) // 2
                err.append(4 * sum(second) - true)
            assert sum(err) == 0
            assert sum(x*x for x in err) <= (n1 + 4*n2) * len(err)
            biased += err[0] != 0
            nonzero += any(err)
            cases += 1
    return cases, biased, nonzero


def budgets():
    cases = 0
    for a, masses in product((2**j + t for j in range(9, 50) for t in (-1, 0, 1)),
                              product(range(4), repeat=4)):
        if not any(masses):
            continue
        top = (a - 1).bit_length()
        J = (top + 1) // 2
        m = costs = squares = comparisons = 0
        for j in range(J):
            n = ceil(F(a * masses[j], 4**j * sum(masses))) if j < 4 else 0
            costs += n * 4**j
            m += n
            assert m * 2**j <= 2*a + 2**j
            k = 2 * 4**j
            groups = (m + k - 1) // k
            squares += groups * 4**j
            # Gates of a full bitonic sorter for the padded lengths.
            p, r = divmod(m, k)
            for c, length in [(p, k), (int(r > 0), r)]:
                if c:
                    h = (length-1).bit_length()
                    comparisons += c * 2**h * h*(h+1) // 2
            m = (m + 1) // 2
        assert costs <= 2*a and costs + squares <= 10*a
        assert m <= 2*isqrt(a)+3 and comparisons <= 128*a
        cases += 1
    return cases


def carries():
    cases = 0
    for coeff, step in product(((0, 1, 3), (9, 7, 13), (317, 0, 21)), (1, 8, 32)):
        limit = sum(coeff) + 4*step
        width = (limit + 1).bit_length()
        for threshold, z, raw in product(range(1, limit + 2), range(5),
                                          product((0, 1), repeat=3)):
            expected = z*step + sum(map(prod, zip(coeff, raw))) >= threshold
            base = 2**width - threshold
            carry = []
            for j in range(width):
                masked = [x for x, w in zip(raw, coeff) if w & 2**j]
                masked.append((base >> j) & 1)
                if 2**j == step:
                    masked += [1]*z + [0]*(4-z)
                carry = sorted(masked + carry, reverse=True)[1::2]
            assert bool(sum(carry)) == expected
            cases += 1
    return cases


if __name__ == "__main__":
    print("thinning cases, partial keeps, biases without thinning", thinning())
    print("compaction cases, biases always odd, nonconstant errors", errors())
    print("budget schedules", budgets())
    print("exact carries", carries())
