"""Exact checks of the activation toll and rounded positive pairs."""
from fractions import Fraction as F
from itertools import product


def gamma_check():
    count = 0
    for size in range(1, 41):
        for k in range(size + 1):
            z = 7 * F(k, size)
            b = 1 + 64 * z
            low = 3 + 1024 * z**2
            assert low > b and low >= 1 + b**2 / 8
            assert 3 + 64 * z > b
            for index in range(9):
                r = F(index, 8)
                assert 2 * z * r - r**2 <= z**2
                count += 1
    return count


def compress():
    count = 0
    for scale, length in product(range(1, 10), repeat=2):
        total = length * scale
        for threshold in range(0, total + 1, max(1, scale - 1)):
            previous = {}
            for a in range(total + 1):
                for b in range(a + 1):
                    vetoes = tuple(j * scale <= b for j in range(1, length + 1))
                    upper = tuple(v or (j * scale + threshold <= a)
                                  for j, v in enumerate(vetoes, 1))
                    new = (sum(upper), sum(vetoes))
                    assert new == (max(b // scale, (a - threshold) // scale), b // scale)
                    assert all(not v or t for t, v in zip(upper, vetoes))
                    if a - b <= threshold:
                        assert new[0] == new[1]
                    assert (new[0] - new[1] + 1) * scale > a - b - threshold
                    for x in ((a - 1, b), (a, b - 1)):
                        if x in previous:
                            assert all(u <= v for u, v in zip(previous[x], new))
                    previous[a, b] = new
                    count += 1
    return count


def thin():
    tests = 0
    for c, cost, p, n, q, t in product((1, 2, 5), range(1, 6), range(4), range(4), range(4), range(5)):
        if cost > c or p + q > 3:
            continue
        x, y, b, r = F(p, 3), F(n, 3), F(q, 3), F(t, 4)
        before = 27*(x-2*y) - 8*r*b >= c*(1-r*r)
        after = 27*(x/c-2*y/c) - 8*r*b/c >= 1-r*r
        assert before == after and F(cost, c) <= 1
        tests += 1
    return tests


if __name__ == "__main__":
    print("tangents", gamma_check(), "count pairs", compress(), "thinnings", thin())
