"""Exact checks for the six-message equality protocol with one erasure."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def convolution(p, q):
    return [sum(p[x] * q[(z - x) % 6] for x in range(6)) for z in range(6)]


def check():
    # hit[z] is acceptance on a hidden true label shifted by z.
    hit, delta = [[F(0)] * 6 for _ in range(2)]
    for j, inside, outside in [(1, 25, 5), (2, 21, 2)]:
        weight = F(1, 2 * comb(6, j))
        for subset in combinations(range(6), j):
            p = [F(inside if x in subset else outside, 50) for x in range(6)]
            assert sum(p) == 1
            for x in range(6):
                for y in range(6):
                    delta[(x - y) % 6] += weight * p[x] * p[y]
                for y in subset:
                    hit[(y - x) % 6] += weight * p[x]

    beta = F(611, 3125)
    assert delta[0] == F(206, 625)
    assert delta == [beta * (x == 0) + (1 - beta) / 6 for x in range(6)]
    assert hit[0] == F(67, 100) and sum(hit) / 6 == F(1, 4)
    assert F(255, 256) * hit[0] - F(2, 3) == F(11, 15360)
    noise = [F(1)] + [F(0)] * 5
    for d in range(129):
        accept = sum(a * b for a, b in zip(noise, hit))
        assert accept == F(1, 4) + (hit[0] - F(1, 4)) * beta**d
        if d:
            assert accept <= F(103787, 312500) < F(1, 3)
        noise = convolution(noise, delta)
    print("21 subsets, 36 ordered label pairs each, 0 through 128 mismatches OK")
    print("true >= 3417/5120, false <= 103787/312500")


if __name__ == "__main__":
    check()
