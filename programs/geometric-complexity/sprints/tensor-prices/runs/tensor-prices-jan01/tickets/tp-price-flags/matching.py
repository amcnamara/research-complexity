"""Small exact checks of multiplier.md, with prescribed matchings and factors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

checks = Counter()


def g(j):
    return (j-1)*(j-2)//2


def marked():
    # All words, all masks, some large scale integer perturbations.
    r = 4
    k = 3*r
    masks = [sum(1 << i for i in s) for s in combinations(range(k), r)]
    for size in (3, 4, 5):
        x = (1 << size)-1
        good = [a for a in masks if 1 <= (a & x).bit_count() <= 2]
        miss = next(a for a in masks if not a & x)
        for i, j in combinations(range(k), 2):
            pair = (1 << i)+(1 << j)
            assert any((a & pair) == pair for a in good)
            checks["marked coordinates"] += 1
        scale = 1 << (2*k)
        for u in range(1 << k):
            value = scale*sum(g((u & a).bit_count()) for a in good)
            value -= g((u & miss).bit_count())
            assert (u == x and value == -1) or (u != x and value > 0)
            checks["marked signs"] += 1
    for d, j in product((Q(1), Q(1, 13), Q(1, 2**120)), range(16)):
        assert (g(j)+d)*(j+d) == d+d*d+d*comb(j, 2)+3*comb(j, 3)
        checks["pure multipliers"] += 1


def colors(a, x):
    return {i: ("W" if i in a & x else "R" if i in a else "B") for i in a | x}


def match():
    # All six two-subsets on four letters, permuted in each block so
    # that the two sides meet in exactly one letter. One permutation on
    # 36 rows selects between a cycle and its inverse in the second block.
    base = list(map(frozenset, combinations(range(4), 2)))
    cycle = [0, 1, 2, 4, 5, 3]
    assert sorted(cycle) == list(range(6))
    right = {i: frozenset(h+4 for h in a) for i, a in enumerate(base)}
    rows = [base[i] | right[j] for i, j in product(cycle, repeat=2)]
    cols = []
    for i, j in product(cycle, repeat=2):
        x = base[cycle[(cycle.index(i)+1) % 6]]
        x |= right[cycle[(cycle.index(j)+(-1 if i & 1 else 1)) % 6]]
        cols.append(x)
    assert set(rows) == set(cols)
    matched = list(zip(rows, cols))
    for a, x in matched:
        assert len(a & x) == 2
    p = Q(1, 3**6)
    kept_pairs = Q(0)
    for (a, x), (b, y) in product(matched, repeat=2):
        first, second = colors(a, x), colors(b, y)
        same = (a & x) == (b & y)
        s = len(a & b)+len(x & y)
        if all(first[i] == second[i] for i in first.keys() & second.keys()):
            joint = Q(1, 3**len(first | second))
            assert joint <= p*p*3**s
            assert a & y == b & x == (a & x) & (b & y)
            if not same:
                assert len(a & y) < 2 and len(b & x) < 2
            checks["compatible pairs"] += 1
            kept_pairs += joint
        else:
            checks["incompatible pairs"] += 1
    # Direct enumeration independently verifies the survival weights.
    requirements = [colors(a, x) for a, x in matched]
    kept = []
    for assignment in product("WRB", repeat=8):
        kept.append(sum(all(assignment[i] == col for i, col in f.items())
                        for f in requirements))
    assert sum(kept) == p*len(rows)*3**8
    assert sum(z*z for z in kept) == kept_pairs*3**8
    checks["colorings"] += len(kept)


def moments():
    # Compare exact hypergeometric moments against the bound preceding (5)
    # with and without a specified common label, including a sparse alphabet.
    for m, n in ((2, 4), (3, 7), (4, 19), (6, 3600)):
        for t in (3, 9, 81):
            for fixed in (0, 1):
                value = sum(comb(m-fixed, i-fixed)*comb(n-m, m-i)*t**i
                            for i in range(fixed, m+1))
                rate = Q(m, n)
                assert Q(value, comb(n, m)) <= (t*rate)**fixed * (
                    1+(t-1)*rate)**(m-fixed)
                checks["inclusion moments"] += 1


def thresholds():
    for n in (11, 27, 41):
        for L in range(1, n//2+1):
            step = n//L
            for power in (1, 8, 47):
                row = [Q(2**(i*power), 3**power) for i in range(n)]
                col = [Q(1, 2**(j*power)) for j in range(n)]
                lengths = [sum(a*b > 1 for b in col) for a in row]
                rounded = [u-u % step for u in lengths]
                assert len(set(rounded)-{0}) <= 2*L
                assert sum(lengths)-sum(rounded) <= Q(n*n, L)
                for i in range(n):
                    assert all(row[i]*col[j] > 1 for j in range(rounded[i]))
                checks["threshold roundings"] += 1


if __name__ == "__main__":
    marked()
    match()
    moments()
    thresholds()
    print(dict(sorted(checks.items())))
