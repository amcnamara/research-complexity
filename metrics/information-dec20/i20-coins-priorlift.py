"""Exact controls on blind permutation menus and a singular experiment."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import ceil, comb, log, log2


def menus(n):
    # Every subset of words of a fixed type can be the set of good rows.
    # Greedy choice shrinks the uncovered set at least at the average rate.
    count = 0
    peak = 0
    for ones in range(n+1):
        words = [x for x in product(range(2), repeat=n) if sum(x) == ones]
        size = len(words)
        maps = {tuple(words.index(tuple(x[i] for i in order)) for x in words)
                for order in permutations(range(n))}
        for k in range(1, size+1):
            for good in combinations(range(size), k):
                left = set(range(size))
                steps = 0
                while left:
                    covers = [{i for i in left if f[i] in good} for f in maps]
                    best = max(covers, key=len)
                    assert len(best)*size >= len(left)*k
                    left -= best
                    steps += 1
                assert steps*k <= size*(log(size)+2)
                peak = max(peak, steps)
                count += 1
    return count, peak


def ranks():
    count = 0
    for n in range(1, 13):
        harmonic = sum(F(1, i) for i in range(1, n+1))
        for ascending in combinations_with_replacement(range(5), n):
            a = ascending[::-1]
            assert max(i*v for i, v in enumerate(a, 1))*harmonic >= sum(a)
            count += 1
        sharp = [F(1, i) for i in range(1, n+1)]
        assert max(i*v for i, v in enumerate(sharp, 1))*harmonic == sum(sharp)
    return count


def singular(n):
    # Zero bits. The target is x, Y shows each 1 with probability 1/2,
    # and Y=0 for X=0. Optimize the decoder for each observation word.
    words = list(range(1 << n))
    ty = {}
    for k in range(n+1):
        states = [x for x in words if x.bit_count() == k]
        value = sum(max(F(int(y & x == y), 1 << k) for x in states) for y in words)
        assert value == F(sum(comb(n, j) for j in range(k+1)), 1 << k)
        ty[k] = value
    # A decoder guessing zero with probability 2/3 when Y=0 equalizes.
    for x in words:
        k = x.bit_count()
        hit = sum(F(1, 1 << k)*F(2, 3)**(n-k)*F(1, 3)**(k-y.bit_count())
                  for y in words if y & x == y)
        assert hit == F(2, 3)**n
    for p in [F(i, 12) for i in range(13)] + [F(1, 2**(n*n))]:
        mass = {x: (p/2)**x.bit_count()*(1-p)**(n-x.bit_count()) for x in words}
        iid = sum(max(mass[x] for x in words if y & x == y) for y in words)
        assert iid == max(1-p/2, p)**n
        best = max(ty[k]*p**k*(1-p)**(n-k) for k in range(n+1))
        assert best <= iid <= (n+1)*best
    return ty


def padding():
    # Ternary n-types, including the boundary. Verify the slack and
    # domination needed for a center chosen from the full support.
    tested = 0
    for n in range(1, 33):
        for a in range(n+1):
            for b in range(n-a+1):
                for delta in (F(1, 10), F(1, 3)):
                    count = (a, b, n-a-b)
                    p = [(F(k, n)+delta/3)/(1+delta) for k in count]
                    assert sum(p) == 1
                    m = n + ceil(n*delta)
                    assert all(m*q-k >= n*delta/3 for k, q in zip(count, p))
                    tested += 1
    return tested


if __name__ == "__main__":
    print("Rank lists:", ranks(), "Menus (sets, peak):", [menus(n) for n in range(1, 6)])
    table = [singular(n) for n in range(8)]
    checks = 0
    for n, m in product(range(8), repeat=2):
        if n+m >= 8:
            continue
        for k, j in product(range(n+1), range(m+1)):
            assert table[n+m][k+j] >= table[n][k]*table[m][j]
            checks += 1
    print("Singular lengths:", len(table), "Concatenations:", checks, "Padding:", padding())
    for n in (20, 200, 2000):
        avg = F(sum(comb(n, j) for j in range(n//2+1)), (1 << (n//2))*comb(n, n//2))
        print("n, exact half-type exponent vs fair iid:", n,
              (log2(avg.denominator)-log2(avg.numerator))/n, log2(4/3))
