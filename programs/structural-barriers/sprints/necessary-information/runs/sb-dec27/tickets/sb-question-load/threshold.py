"""Exact finite checks of threshold.md. No optimization is used."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def cuts(n, b):
    weights = [b**i * (1-b)**(n-i) for i in range(n+1)]
    total = F(0)
    hits = [[F(0) for _ in range(n)] for _ in range(n)]
    load = [F(0)]*n
    for bits in product((0, 1), repeat=n):
        wt = weights[sum(bits)]
        total += wt
        for v in range(n):
            if not bits[v]:
                load[v] += wt
                for x in range(n):
                    if bits[x]:
                        hits[x][v] += wt
    assert total == 1
    for v in range(n):
        assert load[v] == 1-b
        for x in range(n):
            assert hits[x][v] == (x != v)*b*(1-b)
    return n*n


def caps():
    count = 0
    for g in range(8, 92):
        H = g*g
        b, u = 1-F(1, g), 1-F(4, g)
        r = F(3, 4)
        price = H*u/b/(1-b)+comb(H, 2)*(1-u)/r/(1-r)
        load = 2*u/b+(1-u)/r
        assert price <= 12*g**3 and load <= 2
        for j in range(129):
            e = F(j, 256)
            weight = F(3, 2)*e
            assert (1-weight)*load+weight/r <= 2-e
            if e:
                v = 2/(2+e)
                assert 2/v == 2+e and H/v/(1-v) <= 4*H/e
            count += 1
    return count


def fractions():
    checks = 0
    for n in range(2, 81):
        for size in range(1, n):
            d = F(size, n-1)
            for num in range(n-size+1):
                f = F(num, n)
                assert f <= 1-d+F(1, n)
                assert f*f <= f*(1-d)+f/n
                checks += 1
    return checks


def blocks():
    count = 0
    edges = list(map(frozenset, combinations(range(6), 2)))
    for pattern in product((0, 1), repeat=len(edges)):
        block = [e for e, b in zip(edges, pattern) if b]
        if all(a & b for a, b in combinations(block, 2)):
            assert len(set().union(*block)) >= len(block)
            count += 1
    return count


if __name__ == "__main__":
    print("color incidences", sum(cuts(n, b) for n in (3, 6, 9)
                                   for b in (F(7, 8), F(3, 4), F(5, 6))))
    print("load comparisons", caps())
    print("exclusion fraction comparisons", fractions())
    print("intersecting blocks", blocks())
