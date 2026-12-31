"""Exact checks for the two-level variation argument, using only Python."""
from fractions import Fraction
from itertools import combinations, product
from random import Random


def sparse_match(rows, weights):
    """Pick original augmented rows and match their weighted sum exactly."""
    pivots = {}
    t = len(rows)
    for i, row in enumerate(rows):
        v = list(map(Fraction, row))
        unit = [Fraction(i == j) for j in range(t)]
        for j in sorted(pivots):
            base, coefficients = pivots[j]
            x = v[j]
            v = [a - x * b for a, b in zip(v, base)]
            unit = [a - x * b for a, b in zip(unit, coefficients)]
        if any(v):
            j = next(j for j, x in enumerate(v) if x)
            pivots[j] = ([x / v[j] for x in v], [x / v[j] for x in unit])
    target = [sum(x * a for x, a in zip(col, weights)) for col in zip(*rows)]
    rest = target.copy()
    result = [Fraction(0)] * t
    for j in sorted(pivots):
        base, coefficients = pivots[j]
        x = rest[j]
        result = [a + x * b for a, b in zip(result, coefficients)]
        rest = [a - x * b for a, b in zip(rest, base)]
    assert not any(rest)
    assert sum(bool(x) for x in result) <= len(rows[0])
    assert [sum(x * a for x, a in zip(col, result)) for col in zip(*rows)] == target
    return result


def test_match():
    random = Random(31)
    count = signed = 0
    for r in range(5):
        for size in range(1, 11):
            for _ in range(32):
                rows = [[random.randint(-2, 2) for _ in range(r)]
                        + [random.randrange(4)] for _ in range(size)]
                rows[0][-1] = 1
                if r > 1 and count % 2 == 0:
                    for row in rows:
                        row[1] = 2 * row[0]
                raw = [random.randrange(1, 6) for _ in rows]
                scale = Fraction(2, sum(a * row[-1] for a, row in zip(raw, rows)))
                w = sparse_match(rows, [a * scale for a in raw])
                assert sum(a * row[-1] for a, row in zip(w, rows)) == 2
                count += 1
                signed += min(w) < 0
    assert signed > 0
    return count, signed


def test_aggregate():
    count = 0
    for d in range(5, 11):
        for k in range(2, 5):
            size = d + k
            # Diagonal mixed matrices. The all-ones combination vanishes.
            diag = [(1,) * size] + [tuple(-int(j == i) for j in range(size))
                                    for i in range(size)]
            assert not any(sum(col) for col in zip(*diag))
            assert sum(sum(col) != 0 for col in zip(*diag[1:])) == size
            assert all(sum(x != 0 for x in row) == 1 for row in diag[1:])
            # A nonzero payment lets us normalize the first weight to one.
            for h in range(k):
                for chosen in combinations(range(1, size+1), h):
                    for signs in product((-1, 1, 2), repeat=h):
                        z = list(diag[0])
                        for i, a in zip(chosen, signs):
                            z = [x + a*y for x, y in zip(z, diag[i])]
                        assert sum(x != 0 for x in z) >= size - k + 1 > d - 2
                        count += 1
    # High ranks separately need not imply the signed assertion.
    assert sum(x != 0 for x in (1, 1, 1)) == 3
    first, second = (1, 1, 1), (1, 1, 2)
    assert all(first) and all(second)
    assert sum(x != y for x, y in zip(first, second)) == 1
    return count


if __name__ == "__main__":
    print("Matching trials and trials using a negative weight", *test_match())
    print("Sparse signed diagonal combinations", test_aggregate())
