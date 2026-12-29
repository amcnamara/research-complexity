"""Finite controls for the per-test truncation and all-bin difference."""
from itertools import product


def monotone(n):
    for truth in product((0, 1), repeat=1 << n):
        if all(truth[x] <= truth[x | (1 << i)] for i in range(n) for x in range(1 << n)):
            yield truth


def polynomial_price():
    checks = 0
    for sizes in product(range(6), repeat=4):
        for slack in (0, 1, 3):
            w = sum(sizes) + slack
            for limit in range(1, 6):
                cutoff = w // limit
                heavy = {i for i, length in enumerate(sizes) if length > cutoff}
                assert len(heavy) < limit
                for i, length in enumerate(sizes):
                    if i not in heavy:
                        for a in range(length + 1):
                            for y in (0, 1):
                                assert a + 1 - y <= cutoff + 1
                                checks += 1
    return checks


def cofactors():
    checks = 0
    for n in range(5):
        for table in monotone(n):
            for heavy in range(1 << n):
                for x in range(1 << n):
                    value = any(table[(x & ~heavy) | guess] and (guess & x) == guess
                                for guess in range(1 << n) if guess & ~heavy == 0)
                    assert value == table[x]
                    checks += 1
    return checks


def pooled():
    checks = 0
    for b in range(1, 11):
        for row in range(b):
            for supplied in product((0, 1), repeat=b):
                lower = [row > j for j in range(b)]
                upper = [row > j or (row >= j and supplied[j]) for j in range(b)]
                assert sum(upper) - sum(lower) == supplied[row]
                checks += 1
    return checks


if __name__ == "__main__":
    print("truncations", polynomial_price(), "cofactors", cofactors(), "bin totals", pooled())
