"""Response functions, with rows encoded as binary integers and exact weights."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod
from counts import span, rank_law


def response(prefix, d, p, b):
    answer = [F(0) for _ in range(2**d)]
    for mask in product((False, True), repeat=len(prefix)):
        a = sum(mask)
        weight = p**a * (1-p)**(len(mask)-a)
        keep = [row for row, flag in zip(prefix, mask, strict=True) if flag]
        for y in range(len(answer)):
            lack = d - span(keep+[y])
            answer[y] += weight * rank_law(b, lack)[lack]
    return answer


def plane():
    cases = 0
    for n in range(6):
        for hist in combinations_with_replacement(range(4), n):
            order = [0]+sorted(range(1, 4), key=lambda y: -hist.count(y))
            for p in map(F, (0, "1/3", "3/4", 1)):
                for b in range(3):
                    values = response(hist, 2, p, b)
                    assert [values[y] for y in order] == sorted(values)
                    for y in (1, 2, 3):
                        outside = n-hist.count(0)-hist.count(y)
                        assert values[y] == 1-F(1, 2**b)*(1-p)**outside
                    cases += 1
    print("plane formula and order checks", cases)


def crossing():
    hist = (1, 4, 4, 4, 6, 6, 7)
    a, b = [response(hist, 3, p, 0) for p in (F(1, 10), F(9, 10))]
    assert a[1] < a[2] and b[1] > b[2]
    # The pair covariance is still nonnegative.
    assert 8 * sum(x*y for x, y in zip(a, b, strict=True)) >= prod(map(sum, (a, b)))
    print("common order fails", a[1:3], b[1:3])


if __name__ == "__main__":
    plane()
    crossing()
