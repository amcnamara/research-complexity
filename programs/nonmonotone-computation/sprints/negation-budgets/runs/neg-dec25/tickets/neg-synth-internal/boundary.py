"""Exact finite controls for the comparison. Standard library, no synthesis."""

from fractions import Fraction
from itertools import product
from math import ceil, gcd


def threshold_test():
    formats = comparisons = no_constant_tape = 0
    examples = {}
    for t in range(1, 81):
        for a in range(t // 2 + 1, t + 1):
            if gcd(a, t) != 1:
                continue
            p = Fraction(a, t)
            gamma = 2 * p - 1
            dyadic = t & (t - 1) == 0
            for q in range(10):
                formats += 1
                b = (1 << q) - 1
                width = b // gamma
                g = t * b - (2 * a - t) * width
                assert 0 <= g < 2 * a - t
                # For positive b, zero remainder is precisely divisibility
                # by the numerator of reduced signed advantage.
                assert (g == 0) == (b % gamma.numerator == 0)
                predicted = b == 0 or dyadic or g > 0
                bound = max(1, t, 2 * width * (t - 1))
                first = None
                previous = 0
                for h in range(bound.bit_length() + 1):
                    words = 1 << h
                    needed = ceil(words * p)
                    # Direct scoring of the requisite correct fraction.
                    errors = words - needed
                    capacity = (words * b) // (words - 2 * errors)
                    assert previous <= capacity <= width
                    previous = capacity
                    if h <= 5:
                        k = next(i for i in range(words + 1) if i * t >= words * a)
                        assert k == needed
                    excess = (-a * words) % t
                    fits = 2 * width * excess <= words * g
                    assert fits == (capacity == width)
                    if fits and first is None:
                        first = h
                    comparisons += 1
                assert (first is not None) == predicted
                no_constant_tape += first is None
                if (a, t) in {(2, 3), (3, 4), (5, 7), (5, 6)} and 0 < q <= 4:
                    examples[a, t, q] = (width, first)
    print(f"{formats} formats, {comparisons} tape tests, "
          f"{no_constant_tape} with no constant tape by the criterion")
    for key, value in examples.items():
        print("a,t,q =", key, "width and first h =", value)


def controls():
    # Integer masses on the cyclic intervals, plus m-l copies of constant one.
    cases = words = 0
    for m in range(2, 13):
        for length in range(1, m):
            intervals = [
                sum(1 << ((i + j) % m) for j in range(length))
                for i in range(m)
            ]
            for x in range(1 << m):
                hits = sum(bool(x & mask) == bool(x) for mask in intervals)
                hits += (m - length) * bool(x)
                assert hits >= m
                if x.bit_count() <= 1:
                    assert hits == m
                words += 1
            cases += 1
    print(f"{cases} OR laws, {words} data words")

    # Each tuple fixes a fair word and tabulates all four data inputs.
    inputs = tuple(product(range(2), repeat=2))
    either = tuple(u | v for u, v in inputs)
    external = [either, either, *(tuple(x[i] for x in inputs) for i in (0, 1))]
    internal = [tuple((u & v) | ((u | v) & (r | s)) for u, v in inputs)
                for r, s in inputs]
    for rows in (external, internal):
        assert list(map(sum, zip(*rows))) == [0, 3, 3, 4]
    joint = [sum(row[1] == row[2] == 0 for row in rows)
             for rows in (external, internal)]
    assert joint == [0, 1]
    print("simultaneous rejections per four words", joint)


if __name__ == "__main__":
    threshold_test()
    controls()
