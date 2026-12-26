"""Small finite checks for density.md. All graph tests concern degree counts."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def modal():
    cases = 0
    for a in range(6):
        for b in range(6):
            cols = Counter()
            for pos in product(range(3), repeat=a+b):
                cols[tuple(pos[:a].count(i)+b-pos[a:].count(i) for i in range(3))] += 1
            assert sum(cols.values()) == 3**(a+b)
            assert max(cols.values()) * (a+b+1)**3 >= 3**(a+b)
            cases += 1
    print("modal triples", cases)


def fibre():
    # Six core rows, two private, one full, three partial and one extra column.
    p, n = 6, 5
    core = (5, 5, 6, 6, 7, 8)
    spare = (4, 1, 1, 1, 2)
    M = (p*(p-1) - sum(core) + sum(spare)) // 2
    assert M == 1
    count = Counter()
    canonical = 0
    for a in range(M+1):
        for holes in combinations(list(combinations(range(p), 2)), a):
            needs = [core[i] - p+1 + sum(i in e for e in holes) for i in range(p)]
            for inside in combinations(list(combinations(range(n), 2)), M-a):
                sums = [spare[j] - sum(j in e for e in inside) for j in range(n)]
                for rows in product(*(combinations(range(n), k) for k in needs)):
                    if [sum(j in row for row in rows) for j in range(n)] != sums:
                        continue
                    assert sum(map(len, rows[:2])) <= 2*a
                    assert sum(0 not in row for row in rows[2:]) <= 2*M
                    assert sum(4 in row for row in rows) <= 2*M
                    count[a] += 1
                    if holes == ((2, 3),) and rows[2:4] == ((0, 4), (0, 4)):
                        canonical += 1
    assert len(count) == 2 and canonical == 3
    print("fibre", sorted(count.items()), "modal placements", canonical)


def permutation_bound():
    # Condition on a fixed abstract set of missing edges, uniform permutations
    # within two degree classes. Average over one or two target edges.
    classes = [range(4), range(4, 8)]
    pairs = [(0, 1), (2, 6)]
    tests = 0
    for holes in combinations(list(combinations(range(8), 2)), 2):
        freq = [0, 0]
        for L, R in product(*(permutations(c) for c in classes)):
            image = L+R
            for j, (a, b) in enumerate(pairs):
                if tuple(sorted((image[a], image[b]))) not in holes:
                    break
                freq[j] += 1
        # Same-class pair among six, then cross-class pair among eight.
        assert 6*freq[0] <= 2*24**2
        assert 8*freq[1] <= freq[0]
        tests += 1
    print("two-class missing patterns", tests)


def margins():
    tests = 0
    for V in range(30000, 32000, 11):
        N = comb(V, 2)
        K = (V+1)//2
        p = K+120
        A = p-V//32
        L = A-200
        M0, M = 350, 300
        assert A <= K-3
        for w in ((N+2)//3, N//2, 2*N//3):
            X = w - comb(p, 2) + M
            f = (X-2*M0)//A-1
            rem = X - 2*M0 - f*A
            assert 0 < f and f+3 < V-p
            assert A <= rem < 2*A
            n2 = L//8
            n3, more = divmod(rem-3*n2, 3)
            n1 = n2+more
            n0 = L-n1-n2-n3
            assert min(n0, n1, n2, n3) >= L//10
            assert n1+2*n2+3*n3 == rem
            tests += 1
    print("integer margins", tests)


if __name__ == "__main__":
    modal()
    fibre()
    permutation_bound()
    margins()
