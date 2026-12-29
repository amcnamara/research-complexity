"""Exhaustive checks of the local monotone guards and overlapping padding."""
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def checks():
    slices = 0
    for n in range(6):
        for x in bits(n):
            a = sum(x)
            for i in range(n):
                assert (a - x[i] >= a) == (not x[i])
            for y, unmatched in bits(2):
                for k in range(n + 1):
                    test = 1 - y if k == a else unmatched
                    assert (a + 1 - y >= k + 1) == (a > k or (a >= k and test))
                    slices += 1
    return slices


def weighted():
    supports = ((0, 1), (1, 2, 3), (), (2, 4), (0, 1, 2, 4), (3,))
    families = ((0, 1, 3), (1, 2, 4, 5), (2,), (), (0, 1, 4))
    occurrences = [[sum(i in supports[j] for j in test) for i in range(6)]
                   for test in families]
    d = [max(1, *column) for column in zip(*occurrences)]
    assert d == [2, 3, 2, 2, 1, 1]
    count = 0
    for z in bits(6):
        h = sum(w * x for w, x in zip(d, z))
        for y in bits(len(supports)):
            padding = [sum(z[i] for i in s) + 1 - y[j] for j, s in enumerate(supports)]
            for used, test in zip(occurrences, families):
                rest = sum((w - a) * x for w, a, x in zip(d, used, z))
                supplement = rest + sum(padding[j] for j in test)
                for width, answer in product(range(1, 7), (0, 1)):
                    local = sum(y[j] for j in test) + width * answer
                    total = local + supplement
                    assert total == h + len(test) + width * answer
                    assert (total >= (h // width + 1) * width + len(test)) == answer
                    count += 1
    return count


if __name__ == "__main__":
    print("slice guards", checks(), "padded tests", weighted())
