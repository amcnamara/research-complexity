"""Exact small controls and integer budget checks. Run with Python 3.10+."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def visits():
    # Two visits, separated by a fixed 0 on the input. Each step draw
    # is a uniform two-bit choice kept internally until the visit ends.
    first = ({0, 1, 2}, {2, 3})
    last = ({0, 2}, {0, 1, 3})
    labels = set(product(range(4), repeat=2))
    paths = {(x, y): {(u, v) for u, v in labels if u in first[x] and v in last[y]}
             for x, y in product((0, 1), repeat=2)}
    assert [len(p) for p in paths.values()] == [6, 9, 4, 6]
    assert len(paths[0, 0] & paths[1, 1]) == 1
    pairs = Counter((u, v) for u, _ in paths[0, 0] for _, v in paths[1, 1])
    assert set(pairs) == paths[0, 1] and set(pairs.values()) == {4}
    assert sum(pairs.values()) == 36 and len(labels) == 16
    assert Fraction(len(paths[0, 1]), len(labels)) == Fraction(9, 16)

    # On x0y, the first part consumes x and the second consumes 0y.
    # Stalls are internal. Removing durations loses the deadline.
    def finish(x, y):
        return (1 + x) + (2 + (1 - y))

    assert finish(0, 0) == finish(1, 1) == 4 < finish(1, 0)
    # On xy, the first part checks y but hands it over unconsumed.
    def port(x, y):
        if x == y:
            return 2, "reset", 1, 1, y
        return None

    assert port(0, 0)[:-1] == port(1, 1)[:-1]
    assert port(0, 0) != port(1, 1) and port(0, 1) is None


def coins():
    # An input-independent chance of accepting has no success gap.
    rare = [Fraction(sum(i == 0 for i in range(64)), 64) for _ in range(256)]
    assert min(rare) == max(rare) == Fraction(1, 64)
    # Separate control on equality. The schedule omits one of four bit pairs.
    p = {(x, y): Fraction(sum((x ^ y) & ~(1 << i) == 0 for i in range(4)), 4)
         for x, y in product(range(16), repeat=2)}
    assert min(v for (x, y), v in p.items() if x == y) == 1
    assert max(v for (x, y), v in p.items() if x != y) == Fraction(1, 4)
    assert all((0 ^ (1 << i)) & ~(1 << i) == 0 for i in range(4))
    # At reference zero, schedule i accepts just zero and the ith unit vector.
    # A one-bit mask chosen after the schedule always has NO density 1/2.
    # No fixed NO word gets more than 1/4.
    accepts = [{0, 1 << i} for i in range(4)]
    assert all(len({0, 1 << i} & (a - {0})) == 1 for i, a in enumerate(accepts))
    assert max(sum(y in a for a in accepts) for y in range(1, 16)) == 1


def changes():
    # Four consumptions in seven steps. Binary membership of the active
    # task suffices, even when the actual color partition has many colors.
    tested = 0
    for steps in combinations(range(7), 4):
        for active in product(range(2), repeat=7):
            tags = [active[i] for i in steps]
            flips = {j + 1 for j in range(3) if tags[j] != tags[j + 1]}
            ports = [sum(s <= i for s in steps) for i in range(6)
                     if active[i] != active[i + 1]]
            assert flips <= set(ports)
            assert len(flips) <= len(ports)
            tested += 1
    return tested


def select():
    # Counts are tiny here. Include empty and expensive colors.
    tested = 0
    parts = [(0, 0)] + list(product(range(1, 4), range(5)))
    for data in product(parts, repeat=4):
        n = sum(j for j, _ in data)
        b = sum(c for _, c in data)
        for h in range(n - b):
            chosen = list(data)
            j, c = n, b
            while j > h + 3 + c:
                i = next((i for i, (a, p) in enumerate(chosen) if n*p >= b*a), 0)
                a, p = chosen.pop(i)
                j, c = j-a, c-p
                assert n*c <= b*j
            assert h + 1 + c <= j <= h + 3 + c
            assert c <= b*(h + 3)//(n - b)
            tested += 1
    return tested


def local_density():
    # For all accepted NO subsets on three positions, count uniform
    # replacements directly, retaining all duplicate completions.
    n = 3
    masks = [j for j in range(1 << n)
             if ((j ^ (j >> 1)) & 3).bit_count() <= 1]
    assert len(masks) == 6
    tested = 0
    for x in range(1 << n):
        for bad in range(1 << (1 << n)):
            counts = [sum((bad >> ((x & ~j) | (v & j))) & 1 for v in range(1 << n))
                      for j in masks]
            for c in range(3):
                near = max(counts) * (1 << (c+1)) >= 1 << n
                prob = Fraction(sum(counts), len(masks) << n)
                assert prob >= Fraction(int(near), len(masks) << (c+1))
                tested += 1
    return tested


def budgets():
    tested = 0
    for n in (48, 49, 52, 63, 64, 65, 100, 128, 256, 512, 1024):
        N = 1 << n
        lo, hi = (1 << 21)*n**3, N//(64*n)
        for s in sorted({lo, lo+1, hi, isqrt(lo*hi), (1 << (n//2)) - 1}):
            if not lo <= s <= hi:
                continue
            f = s.bit_length() - 1
            r = s//(64*n*n)
            g = r.bit_length() - 1
            p = 1 << (n.bit_length()-1)
            k = 16*(p*g*r//32)
            h = (2*f+6)*s + f + 2
            assert 65536*n <= k <= (s*f)//(128*n)
            assert s*f < 4096*n*k
            assert h <= 3*n*s
            limit = N*k//(65536*n)
            published = N*s*f//((1 << 28)*n*n)
            assert N <= published <= limit
            for L in sorted({0, N-1, N, N+1, published, limit-1, limit}):
                e = isqrt(n*(L+N)*k//N) + 1
                b = 11*e
                u, v = (L+N)//b, N//k
                B = 146*n + 322*n*u + 328*n*v + 2*b*v
                assert 180*e <= k and B*k <= 54*e*N
                assert 10*B <= 3*N and B+h < N
                C = B*(h+k)//(N-B)
                E = C + (n+1)*(C//(15*n))
                assert E*k <= 83*e*(h+k) and 8*E <= B
                assert E*E*N*k <= (166*(h+k))**2*n*(L+N)
                if n == 256 and s == lo and L in {N, published}:
                    print(f"n={n} S={s} L={'N' if L == N else 'L0'} "
                          f"k={k} H={h} B={B} C={C} E+2={E+2}")
                    if L == N:
                        assert E + 4 < s < B
                tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Checks require Python assertions")
    visits()
    coins()
    print("visits and coins passed")
    for check in (changes, select, local_density, budgets):
        print(check.__name__, check())
