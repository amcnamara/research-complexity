"""Small exact checks for transfer between pointwise negation budgets."""

from fractions import Fraction
from itertools import product


def cyclic_tables():
    tables = 0
    for a in range(1, 37):
        for b in range(a + 1):
            hits = [0] * (2 * a + 2)
            for start, coin in product(range(a), (0, 1)):
                values = [0]
                for j in range(a):
                    values.extend((1, 0) if (j - start) % a < b else (coin, coin))
                values.append(1)
                drops = 0
                previous = 0
                for i, y in enumerate(values):
                    hits[i] += (y == i % 2)
                    drops += (i > 0 and values[i - 1] > y)
                    score = 2 * drops + y
                    assert previous <= score
                    previous = score
                assert drops == b
                tables += 1
            assert hits[0] == hits[-1] == 2 * a
            assert all(v == a + b for v in hits[1:-1])
    return tables


def joint_scores():
    profiles = 0
    for r, copies in ((2, 4), (3, 4), (4, 3), (5, 3), (3, 5)):
        for scores in product(range(2 * r), repeat=copies):
            total = sum(z // 2 for z in scores)
            combined = 2 * total + int(all(z % 2 for z in scores))
            for j in range(copies * (r - 1) + 1):
                odd = all(total - z // 2 + (z + 1) // 2 >= j + 1 for z in scores)
                assert odd == (combined >= 2 * j + 1)
            profiles += 1
    return profiles


def rounding():
    checked = 0
    for q in range(4):
        b = 2 ** q - 1
        for gamma in (Fraction(1), Fraction(1, 2), Fraction(1, 3), Fraction(2, 5)):
            cap = b // gamma
            for m in range(1, 28):
                width = m * b // (cap + 1) + 1
                limit = (m - width) // 2
                for votes in range(m + 1):
                    if abs(2 * votes - m) < width:
                        continue
                    label = int(2 * votes > m)
                    for rank in range(m * b + 1):
                        cell = rank // width
                        assert cell <= cap
                        assert label == int(rank + votes >= (cell + 1) * width + limit)
                        checked += 1
    return checked


def adjacent():
    checked = 0
    for k in range(65):
        u = 2 ** k
        source = 2 * u - 1
        target = u - 1
        assert 1 + source // (target + 1) == 2
        assert 1 + 3 * source // (3 * target + 1) == (4 if k == 0 else 3)
        if k:
            threshold = Fraction(target, source)
            assert threshold >= Fraction(1, 3)
            assert target // threshold == source
            assert target // (threshold + Fraction(1, 8 * u)) < source
        checked += 1
    return checked


if __name__ == "__main__":
    print("cyclic tables", cyclic_tables())
    print("joint profiles", joint_scores())
    print("sample sums", rounding())
    print("adjacent budgets", adjacent())
