"""Rational tests for slot hitting, joint charges and short dummy fields."""
from fractions import Fraction as F
from itertools import combinations, product


def hit():
    count = 0
    for d, n in product(range(1, 24), range(17)):
        for i in range(d+1):
            p = F(i, d)
            assert p*(1-p)**n <= F(1, n+1)
            count += 1
    return count


def bits(n):
    return list(product(range(2), repeat=n))


def test_prefixes(independent):
    if independent:
        fields = [1, 2, 2, 3]
        lengths = [tuple(int(i == j)*r for i, r in enumerate(fields))
                   for j in range(len(fields))]
    else:
        fields = [2, 3]
        lengths = [(0, 1), (1, 0), (2, 1), (2, 3), (1, 3)]
    words = list(product(*(bits(n) for n in fields)))

    def report(x, i):
        return tuple(w[:r] for w, r in zip(x, lengths[i]))

    cells = 0
    for size in range(1, len(lengths)+1):
        for chosen in combinations(range(len(lengths)), size):
            needed = [max(lengths[i][j] for i in chosen) for j in range(len(fields))]
            charge = sum(needed)
            for x in words:
                bundle = [w[:m] for w, m in zip(x, needed)]
                for i in chosen:
                    assert report(bundle, i) == report(x, i)
                matching = sum(all(report(y, i) == report(x, i) for i in chosen)
                               for y in words)
                assert matching * 2**charge == len(words)
                cells += 1
    return cells


def tail():
    # Fresh uniform hidden mask makes the masked fields input-independent,
    # and removing it from the named prefixes preserves correctness exactly.
    trials = 0
    for d in range(1, 7):
        words = bits(d)
        for x in words:
            result = set()
            for mask in words:
                z = tuple((a+b) % 2 for a, b in zip(x, mask))
                result.add(z)
                for i in range(1, d+1):
                    reported = tuple((a+b) % 2 for a, b in zip(z[:i], mask))
                    assert reported == x[:i]
                    trials += 1
            assert len(result) == len(words)
    return trials


if __name__ == "__main__":
    print("missed", hit())
    print("independent fields", test_prefixes(True))
    print("overlapping prefixes", test_prefixes(False))
    print("masked prefix checks", tail())
