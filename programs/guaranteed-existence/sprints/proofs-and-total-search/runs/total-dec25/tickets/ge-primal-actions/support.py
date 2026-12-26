"""Exact restriction witnesses for both symmetric constructions."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, prod
from single import by_rows, by_holes, subsets


def slices(p, z, axis, m, n):
    pairs = [(i, j) if axis == 0 else (j, i) for i, j in p]
    zeros = [(i, j) if axis == 0 else (j, i) for i, j in z]
    d = (m, n)[axis]
    return tuple(sorted((tuple(sorted(j for i, j in pairs if i == k)),
                         tuple(sorted(j for i, j in zeros if i == k)))
                        for k in range(d)))


def analyze(code):
    d = len(code)
    sizes = Counter(code)
    (positives, negatives), copies = sizes.most_common(1)[0]
    t = d-copies
    cost = factorial(d)//prod(factorial(x) for x in sizes.values())
    assert cost >= comb(d, min(t, d//2))
    if copies > 1:  # Only invoked on terms with matching positives.
        assert not positives
    return cost, t, frozenset(negatives), copies > 1


def verify(m, n, axis, make):
    rows, holes = frozenset(range(m)), frozenset(range(n))
    f = make(rows, holes)
    by_code = Counter()
    columns = []
    for (p, z), c in f.items():
        empty = [i for i in rows if all((i, j) in z for j in holes)]
        if not empty or any(len(set(x)) < len(p) for x in zip(*p)):
            continue
        code = slices(p, z, axis, m, n)
        by_code[code] += 1
        columns.append((p, z, c, min(empty), code))

    desc = {code: analyze(code) for code in by_code}
    assert all(desc[b][0] == count for b, count in by_code.items())
    tests = matches = 0
    used = set()
    for K in subsets(holes):
        occupied = sorted(holes-K)
        for u in permutations(sorted(rows), len(occupied)):
            P = frozenset(zip(u, occupied))
            U = set(u)
            free = frozenset(product(rows-U, K))
            completions = [(frozenset(zip(v, sorted(K))), set(v))
                           for v in permutations(sorted(rows-U), len(K))]
            tests += 1
            response = 0
            for p, z, c, i, code in columns:
                if P & z or not p <= P | free:
                    continue
                assert i not in U
                # Sum signed injection contributions without cancellations.
                for M, L in completions:
                    if i in L or not p-P <= M or not M <= p | z:
                        continue
                    response += c*(-1)**(len(K)-len(p-P))
                    matches += 1
                    used.add(code)
                    cost, t, Z, repeated = desc[code]
                    if not repeated:
                        continue
                    if axis == 0:
                        assert len(Z ^ K) <= t
                    else:
                        assert i in Z
                        assert len(U & Z) + len(L-Z) <= t
                        if m == n+1:
                            assert len((rows-U) ^ Z) <= t
                        W = set((sorted(Z)+sorted(rows-Z))[:len(K)])
                        assert len(W & U) <= t
            assert response == factorial(len(K))
    price = sum(by_code[b] for b in used)
    if axis == 0:
        assert price*(1 if m == 2*n else n+1) >= 2**n
    else:
        a = n//2
        assert price >= Fraction(m, m-n+a)**a
        if m == n+1:
            assert price*2*(n+1) >= 2**m-1
    print(('rows', 'holes')[axis], m, n, 'restrictions/contributions',
          tests, matches, 'used orbits/price', len(used), price)


def counts():
    for n in range(1, 65):
        a, h = n//2, n-n//2
        for t in range(n+1):
            ball = sum(comb(n, j) for j in range(t+1))
            assert ball <= (n+1)*comb(n+1, min(t, (n+1)//2))
            assert ball <= comb(2*n, t)
            ball1 = sum(comb(n+1, j) for j in range(t+1))
            assert ball1 <= 2*(n+1)*comb(n, min(t, a))
            for m in (n+1, 2*n, 3*n+2):
                passed = sum(comb(h, j)*comb(m-h, a-j)
                             for j in range(min(t, a)+1))
                assert (passed*m**a <=
                        comb(m, a)*comb(n, min(t, a))*(m-h)**a)


if __name__ == "__main__":
    counts()
    for n in range(1, 5):
        for m in range(n+1, 2*n+1):
            if m*n <= 20:
                for axis, make in enumerate((by_rows, by_holes)):
                    verify(m, n, axis, make)
