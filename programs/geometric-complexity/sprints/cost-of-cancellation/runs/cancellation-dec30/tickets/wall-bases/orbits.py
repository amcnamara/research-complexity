"""Linear identities for paired labels of a simplex. No support optimization."""
from itertools import combinations, product
from math import comb


def check_tags(n):
    h = (16 * comb(n, 2) - 1).bit_length()
    used = set()
    bits = set(range(h))
    for i, j in combinations(range(n), 2):
        for a, b in product((0, 1), repeat=2):
            available = n - len(bits | {i, j})
            assert available >= (n - h - 4) + 2
            tag = next(t for t in range(2**h)
                       if t not in used and (i >= h or ((t >> i) & 1) == a)
                       and (j >= h or ((t >> j) & 1) == b))
            used.add(tag)
    assert len(used) == 4 * comb(n, 2)
    return len(used)


def check_rotation(m):
    size = m + 1

    def shift(term):
        return tuple(sorted((j + 1) % size for j in term))

    terms = {t for k in (1, 2) for t in combinations(range(size), k)}
    seen = set()
    n = 0
    for term in sorted(terms):
        if term in seen:
            continue
        orbit = []
        t = term
        while t not in seen:
            orbit.append(t)
            seen.add(t)
            t = shift(t)
        assert t == term
        unused = next(t for t in orbit if m in t)
        for target in orbit:
            if m in target:
                continue
            # Unit coefficient on target and -1 on a vanishing monomial.
            a = {term: 0}
            for t in orbit[:-1]:
                a[shift(t)] = a[t] - int(t == target) + int(t == unused)
            assert all(a[t] - a[shift(t)] == int(t == target) - int(t == unused)
                       for t in orbit)
            n += 1
    assert seen == terms and n == m + comb(m, 2)
    return n


def square():
    trials = 0
    for a, b in product(range(17), repeat=2):
        for d, t in ((a, b), (b, a)):
            # Double all coefficients so no division or rounding is needed.
            for sign in (-1, 1):
                x, y, single = d - sign*t, d + sign*t, 2*t
                assert x + y == 2*d and x - y + sign*single == 0
                assert (min(x, y, single) >= 0) == (d >= t)
                trials += 1
    return trials


if __name__ == "__main__":
    print("tags", sum(check_tags(n) for n in (20, 24, 32)))
    print("monomial transfers", sum(check_rotation(m) for m in range(1, 31)))
    print("square gap tests", square())
