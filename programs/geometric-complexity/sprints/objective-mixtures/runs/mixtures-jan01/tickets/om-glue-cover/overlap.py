"""Exact coordinate and incidence checks for overlap.md."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from collections import Counter


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in basis:
                basis[k] = row
                break
            row ^= basis[k]
    return len(basis)


def cycles(p):
    seen = set()
    c = 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return c


def perm_checks(s):
    # Relabeling reduces the two permutations to the identity and p.
    accumulated = 0
    for p in permutations(range(s)):
        c = cycles(p)
        accumulated += c
        matrix = [(1 << (s*i+b)) ^ (1 << (s*p[i]+b))
                  for i in range(s) for b in range(s)]
        assert rank(matrix) == s*(s-c)
        if s <= 3:
            for mask in range(1 << (s*s)):
                rows = [v for i, v in enumerate(matrix) if (mask >> i) & 1]
                assert rank(rows) >= len(rows) - s*c
    harmonic = sum(Fraction(1, i+1) for i in range(s))
    assert accumulated == harmonic*factorial(s)
    return accumulated


def actual(s):
    # Label order left, right, B plus, B minus, then surplus B plus copies.
    nchecks = 0
    for spare in range(4):
        n = 4*s+spare
        for sigma in permutations(range(s)):
            inv = [sigma.index(i) for i in range(s)]
            block = list(range(s)) + inv + list(range(s, 2*s))*2 + [s]*spare
            sign = [1]*s+[-1]*s+[1]*s+[-1]*s+[1]*spare
            face_rows = [t for t in combinations(range(n), 3)
                         if any(block[i] == block[j] and sign[i]*sign[j] == -1
                                for i, j in combinations(t, 2))]
            # All cross-face directions vanish at every tight triple.
            for j, b in product(range(s), repeat=2):
                def score(t):
                    return sum(sign[u]*sign[v] for u, v in combinations(t, 2)
                               if block[u] == j and block[v] == s+b)
                assert all(score(t) == 0 for t in face_rows)
                for pi in permutations(range(s)):
                    for i, a in product(range(s), repeat=2):
                        plus, minus = ((i, s+pi[i], k*s+a) for k in (2, 3))
                        delta = ((i == j) - (pi[i] == sigma[j])) * (a == b)
                        assert score(plus)-score(minus) == 2*delta
                        if spare == 0:
                            # Fourier coefficient of the actual two target losses.
                            t = 0
                            for z in product((-1, 1), repeat=2*s):
                                def mono(e):
                                    return int(len({sign[k]*z[block[k]] for k in e}) == 1)
                                t += z[j]*z[s+b]*(mono(plus)-mono(minus))
                            assert 2*t == delta*(1 << (2*s))
                        nchecks += 1
    return nchecks


def reuse():
    n = 0
    for a in range(1, 6):
        for t in range(1, a+1):
            choices = list(combinations(range(a), t))
            for J in product(choices, repeat=3):
                counts = Counter(k for item in J for k in item)
                cross = sum(len(set(x) & set(y)) for x, y in product(J, repeat=2))
                assert cross == sum(k*k for k in counts.values())
                assert (3*t)**2 <= a*cross
                n += 1
    return n


if __name__ == "__main__":
    print("cycle totals", [perm_checks(s) for s in range(1, 9)])
    print("tight and crossed pairings", [actual(s) for s in (2, 3)])
    print("reuse checks", reuse())
