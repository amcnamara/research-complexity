"""Exact tests of factorial design, row deletion and both literal signs."""

from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, perm, prod


def partial(m, n):
    for k in range(n+1):
        for holes in combinations(range(n), k):
            for rows in permutations(range(1, m+1), k):
                word = [0]*n
                for j, i in zip(holes, rows):
                    word[j] = i
                yield tuple(word)


def subsets(word):
    return product(*((0, i) if i else (0,) for i in word))


def atoms(m, n):
    # Boolean inversion of the positive matching moments.
    mu = Counter()
    for word in partial(m, n):
        k = n-word.count(0)
        for sub in subsets(word):
            mu[sub] += (-1)**(sub.count(0)-word.count(0))*factorial(n-k)
    assert sum(mu.values()) == factorial(n)
    moments = Counter()
    for word, w in mu.items():
        assert w == (-1)**word.count(0)*perm(m-1-n+word.count(0), word.count(0))
        for sub in subsets(word):
            moments[sub] += w
    assert all(moments[v] == factorial(v.count(0)) for v in partial(m, n))
    for i in range(1, m+1):
        deleted = Counter()
        for inj in permutations([j for j in range(1, m+1) if i != j], n):
            for sub in subsets(inj):
                deleted[sub] += (-1)**sub.count(0)
        assert dict(deleted) == {v: w for v, w in mu.items() if i not in v}
    print(f"m={m} n={n} atoms={len(mu)} total={sum(mu.values())}")
    return mu


def masks(m, n, mu):
    # Delete the last row. Row symmetry and hole symmetry allow sorted traces.
    r = m-1
    choices = []
    for denied in range(1 << r):
        accepted = (0,)+tuple(i for i in range(1, m) if not (denied >> (i-1) & 1))
        choices.append((accepted, denied, False))
    for i in range(1, m):
        choices.append(((i,), 1 << (i-1), True))

    @cache
    def count(allowed):
        if not allowed:
            return 1
        return sum(count(tuple(a & ~bit for a in allowed[1:]))
                   for bit in (1 << i for i in range(r)) if bit & allowed[0])

    maxima = [0]*(r*n+1)
    classes = 0
    for indices in combinations_with_replacement(range(len(choices)), n):
        sets, allowed, positives = zip(*(choices[i] for i in indices))
        absolute = count(allowed)
        v = sum(mu[word] for word in product(*sets))
        assert v == (-1)**(n-sum(positives))*absolute
        bj = [a.bit_count() for a in allowed]
        b = sum(bj)
        assert absolute <= prod(bj) and prod(bj)*n**n <= b**n
        maxima[b] = max(maxima[b], absolute)
        classes += 1
    assert classes == comb(len(choices)+n-1, n)
    assert all(x == 0 for x in maxima[:n])
    assert maxima[n] == 1 and maxima[-1] == perm(r, n)
    print(f"mask classes={classes} maxima by extra width={maxima}")


if __name__ == "__main__":
    for m, n in ((2, 1), (4, 2), (6, 3), (5, 4), (8, 4)):
        mu = atoms(m, n)
        if m*n <= 20:
            masks(m, n, mu)
