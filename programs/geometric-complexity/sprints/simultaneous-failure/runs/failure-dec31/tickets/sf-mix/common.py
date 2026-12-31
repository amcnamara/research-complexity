"""Check the two score families on the identical logical columns.

All values are integers after multiplying a normalized loss by 2*p*p.
The probabilities realizing the moments are treated in sections.md.
"""

from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check(p):
    rows = 0
    signs = list(product((-1, 1), repeat=p))
    columns = [(1, *bits) for bits in product((0, 1), repeat=p - 1)]
    for sigma in signs:
        a = (sigma[0] - sum(sigma[1:]), *(2 * x for x in sigma[1:]))
        assert sum(map(abs, a)) <= 3 * p
        shift = dot(a, a)
        assert shift <= 2 * p * p
        assert any(dot(sigma, z) == 0 for z in signs)
        for v in columns:
            z = tuple(2 * x - 1 for x in v)
            score = 2 * p * p * dot(a, v)**2 + shift
            assert score == 2 * p * p * dot(sigma, z)**2 + shift
            rows += 1
    for _, *data in columns[1:]:
        a = (1, *(-x for x in data))
        for v in columns:
            hit = sum(x * y for x, y in zip(v[1:], data))
            score = 2 * p * p * dot(a, v)**2 + dot(a, a)
            assert score == 2 * p * p * (1 - hit)**2 + (1 + sum(data))
            rows += 1
    print("logical signs, entries checked:", p, rows)


if __name__ == "__main__":
    for size in (4, 6, 8):
        check(size)
