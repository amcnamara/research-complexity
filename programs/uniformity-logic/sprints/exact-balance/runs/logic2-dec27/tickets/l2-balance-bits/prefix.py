"""Small exact projections and replacement charges. No search over laws."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, factorial


def falling(size, t):
    return factorial(t)*comb(size, t)


def feature(word, i, kind):
    site, value = word[i]
    return (1, int(value == 1), int(value == 2), site)[kind]


def check(length, N, m):
    p = min(m, N)
    words = []
    for j, sites in enumerate(combinations(range(length), N)):
        for toggle in (0, 1):
            word = tuple((x, 1 + ((j+x+toggle) % 2)) for x in sites)
            # Whole numbers so even extremely rare branches are exact.
            weight = 1 << ((17*j + 41*toggle) % 191)
            words.append((word, weight))
    records = defaultdict(list)
    totals = defaultdict(int)
    for word, weight in words:
        top = word[0][1] if word[0][0] == 0 else 0
        totals[top] += weight
        for chosen in combinations(word, p):
            records[top, chosen].append((word, weight))
    mass = {key: sum(w for _, w in support) for key, support in records.items()}
    for top, total in totals.items():
        assert sum(mass[key]*factorial(p) for key in records if key[0] == top) == (
            total*falling(N, p))

    repairs = inequalities = 0
    for (top, chosen), support in records.items():
        b = mass[top, chosen]
        last = chosen[-1][0]
        earlier = defaultdict(int)
        bad = 0
        for word, weight in support:
            missed = [y for y in word if y[0] < last and y not in chosen]
            if missed:
                bad += weight
            for y in missed:
                earlier[y] += weight
        for y, weight in earlier.items():
            replacement = tuple(sorted(chosen[:-1]+(y,)))
            assert replacement[-1][0] < last
            assert mass[top, replacement] >= weight
            repairs += 1
        assert bad <= sum(earlier.values())
        if top and chosen[0][0] > 0:
            assert bad == b
        for ell in range(m+1):
            for kind in range(4):
                actual = sum(weight*sum(feature(word, i, kind)*comb(N-1-i, ell)
                                         for i in range(N)) for word, weight in support)
                main = b*sum(feature(chosen, i, kind)*comb(N-1-i, ell)
                             for i in range(p))
                tail = b*length**2*comb(N-p-1, ell) if p < N else 0
                err = bad*length**2*(1 << N)
                assert -err <= actual-main <= tail+err
                if p == N and ell == N-1:
                    assert actual == b*feature(chosen, 0, kind)
                inequalities += 1
    return len(records), repairs, inequalities


def determinant():
    # The exact prefix map when N<=m, with columns in reverse order.
    # Unit diagonal. Test inversion of the first coefficient against noise.
    for N in range(1, 40):
        for r in range(N):
            column = [comb(N-1-r, j) for j in range(N)]
            assert column[N-1] == int(r == 0)
        assert factorial(N)*(1 << (N*N)) <= 1 << (2*N*N)


def amplification():
    weights = {(2, 4, 7): 2**200-1, (1, 2, 5): 1}
    def count(required):
        return sum(weight for w, weight in weights.items() if required.issubset(w))
    initial = Fraction(count({1, 2}), count({2}))
    later = Fraction(count({1, 2, 5}), count({2, 5}))
    assert initial == Fraction(1, 1 << 200) and later == 1
    assert count({1, 2}) >= count({1, 2, 5})  # absolute charge on replacement


if __name__ == "__main__":
    rows = [check(8, N, m) for N in range(1, 8) for m in (2, 3, 4)]
    determinant()
    amplification()
    print("lists, replacements, feature inequalities", *map(sum, zip(*rows)))
    print("nearest omitted marker probability changes from 2^-200 to one")
