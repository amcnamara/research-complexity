"""Exact checks for the pair moment and for repeated exchanges."""

from itertools import combinations, product
from math import comb


def moment():
    m, k, c = 7, 6, 4
    classes = [0, 0, 1, 1, 2, 2, 2]
    two = sum(a == b for a in classes for b in classes)
    pairs = list(combinations(range(k), 2))
    records = [(i, j, r, s) for (i, j), (r, s) in combinations(pairs, 2)
               if len({i, j, r, s}) == 4]
    singles = doubles = 0
    for coeff in product(range(m), repeat=c):
        word = [classes[sum(b * x**i for i, b in enumerate(coeff)) % m]
                for x in range(1, k+1)]
        singles += sum(word[i] == word[j] for i, j in pairs)
        doubles += sum(word[i] == word[j] and word[r] == word[s]
                       for i, j, r, s in records)
    assert singles == m**(c-2) * comb(k, 2) * two
    assert doubles == m**(c-4) * 3 * comb(k, 4) * two**2
    print(m**c, "polynomials, paired totals", singles, doubles)


def exchanges():
    # Four mandatory positions, four disjoint cells with three spare bits each.
    core = set(range(4))
    pool = set(range(4, 16))
    def histogram(word):
        return tuple(sum(x % 4 == i for x in word) for i in range(4))

    cases = 0
    for used in range(4):
        for additions in combinations(pool, used):
            x = core | set(additions)
            for queries in combinations(range(16), 2):
                live = core.difference(queries)
                spare = pool.difference(queries, x)
                # At least six positions initially in cells of live core bits.
                assert len({w for w in spare if w % 4 in live}) >= 6 - used - 2
                v, w = next((w % 4, w) for w in spare if w % 4 in live)
                y = (x - {v}) | {w}
                assert histogram(x) == histogram(y)
                assert x.intersection(queries) == y.intersection(queries)
                assert not core <= y and y | {v} == x | {w}
                cases += 1
    print(cases, "exchange checks")


if __name__ == "__main__":
    moment()
    exchanges()
