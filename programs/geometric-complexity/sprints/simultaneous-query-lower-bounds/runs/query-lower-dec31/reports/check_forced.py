"""Exact finite controls for the conditional deletion and forced-reading argument."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd


def basis(rows):
    """Echelon form over the rationals by integer row operations."""
    pivots = {}
    for row in rows:
        v = list(row)
        for k, w in sorted(pivots.items()):
            if v[k]:
                v = [a*w[k]-b*v[k] for a, b in zip(v, w)]
        if any(v):
            leading = next(i for i, a in enumerate(v) if a)
            scale = gcd(*v)
            pivots[leading] = tuple(a//scale for a in v)
    return tuple(w for _, w in sorted(pivots.items()))


def demands(x, j):
    return tuple((0,)*(len(x)*i) + x + (0,)*(len(x)*(j-i-1)) for i in range(j))


def mix(bank):
    return tuple(tuple(sum(c*z**i for i, c in enumerate(col)) for col in zip(*bank))
                 for z in range(2, len(bank)+2))


def policies(bank, words, j):
    """Use only direct span tests on tiny prescribed banks."""
    n = len(bank)
    ans = {}
    todo = {x: demands(x, j) for x in words}
    for size in range(n+1):
        for subset in combinations(range(n), size):
            rows = basis(bank[i] for i in subset)
            if len(rows) != size:
                continue
            found = [x for x, targets in todo.items() if len(basis(rows+targets)) == size]
            for x in found:
                ans[x] = frozenset(subset)
                del todo[x]
        if not todo:
            return ans
    raise AssertionError('missing full recovery')


def trial(bank, alphabet, m, j, counts):
    words = tuple(product(alphabet, repeat=m))
    K, d, r = len(alphabet), m*j, len(bank)-m*j
    assert len(basis(bank)) == d
    S = policies(bank, words, j)
    assert len(S) == K**m
    full = frozenset(range(d+r))

    @lru_cache(None)
    def support(A):
        return basis(bank[i] for i in sorted(A))

    def price(A, x):
        return len(basis(support(A)+demands(x, j))) - len(support(A))

    def opt(A):
        return frozenset(i for i in A if len(support(A-{i})) == d)

    for q in range(1, d):
        for t in range(q+1):
            W = {x for x in words if len(S[x]) <= t}
            if not W:
                continue
            A, U = full, W
            old = {i: F(sum(i in S[x] for x in W), len(W)) for i in full}
            while len(opt(A)) > len(A)-d+q:
                O = opt(A)
                freq = {i: sum(i in S[x] for x in U) for i in O}
                i = min(O, key=lambda i: (freq[i], i))
                assert freq[i]*len(O) <= t*len(U)
                counts['changed frequencies'] += any(old[k] != F(freq[k], len(U)) for k in O)
                U = {x for x in U if i not in S[x]}
                A = A-{i}
                assert all(S[x] <= A for x in U) and len(support(A)) == d and U
                counts['deletions'] += 1
            assert len(U)*comb(q+r, t) >= len(W)*comb(q, t)
            required = A-opt(A)
            assert len(required) >= d-q
            hits = {x: {i for i in required if price(A-{i}, x)} for x in words}
            assert all(hits[x] <= S[x] for x in U)
            counts['necessary vectors'] += len(U)*len(required)
            for z in {F(1, 2), F(1, K), F(1, 8)}:
                rate = z+(1-z)/K
                for limit in (0, t):
                    mass = F(sum(len(v) <= limit for v in hits.values()), len(words))
                    assert mass**j*z**limit <= rate**len(required)
                estimate = F(len(W)*comb(q, t), len(words)*comb(q+r, t))**j
                assert estimate*z**t <= rate**(d-q)
                counts['tail tests'] += 1
                counts['nontrivial'] += rate**(d-q) < z**t and t > 0
    counts['banks'] += 1
    return S


def main():
    counts = Counter()
    unit = tuple(tuple(int(i == k) for i in range(4)) for k in range(4))
    extra = demands((1, 1), 2) + demands((1, -1), 2) + ((1, 1, 1, -1),)
    for mask in range(32):
        bank = unit+tuple(v for i, v in enumerate(extra) if mask >> i & 1)
        for test in (bank, mix(bank)):
            trial(test, (-1, 1), 2, 2, counts)
            trial(test, (0, 1, 2), 2, 2, counts)
    # In the entire u=2 grid, the two extra diagonal labels can replace
    # all four demanded coordinates of a previously chosen basis.
    plain = trial(unit, range(16), 2, 2, counts)
    redundant = trial(unit+extra[:2], range(16), 2, 2, counts)
    changed = trial(mix(unit+extra[:2]), range(16), 2, 2, counts)
    assert len(plain[(1, 1)]) == 4 and redundant[(1, 1)] == {4, 5}
    assert len(changed[(1, 1)]) > 2
    # A width-three sign block, including a dense change on all eight labels.
    block = tuple(v for y in product((-1, 1), repeat=2) for v in demands((1,)+y, 2))
    table = trial(block, (-1, 1), 3, 2, counts)
    mixed = trial(mix(block), (-1, 1), 3, 2, counts)
    assert set(map(len, table.values())) == {2} and max(map(len, mixed.values())) > 2
    assert counts['changed frequencies'] and counts['nontrivial']
    print(dict(counts))
    print('diagonal cost in original, redundant and mixed banks',
          *(len(P[(1, 1)]) for P in (plain, redundant, changed)))
    print('width-three worst before and after mixing', 2, max(map(len, mixed.values())))


if __name__ == '__main__':
    main()
