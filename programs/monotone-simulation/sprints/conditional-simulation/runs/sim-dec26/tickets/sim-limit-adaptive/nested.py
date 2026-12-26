"""Exact finite checks for nested raw tests and quantile selection."""
from fractions import Fraction as F
from itertools import product


def gate(t, q):
    # Each prefix gives a nested test, with the active prefix selected
    # using only comparisons on the complemented earlier guard bits.
    comp = 0
    for i in range(q):
        d = 2**(q-i-1)
        P = 2**i-1
        hit = any(comp >= P-s and t >= (2*s+1)*d for s in range(P+1))
        assert hit == bool(t & d)
        comp = 2*comp + int(not hit)
    return (2**q - 1) - comp


def nested():
    count = 0
    for q in range(1, 11):
        for t in range(2**q):
            assert gate(t, q) == t
            count += 1
    return count


def leaf(x, i, u, j, K):
    return (u <= K+1-j) or (u <= 2*(K+1)-j and x[i])


def check_leaves():
    count = 0
    for N, K in product(range(1, 7), (1, 3, 7)):
        for x in product((0, 1), repeat=N):
            totals = [0]*K
            for i, u in product(range(N), range(1, 2*(K+1)+1)):
                hits = [leaf(x, i, u, j, K) for j in range(1, K+1)]
                assert hits == sorted(hits, reverse=True)
                totals = [a+b for a, b in zip(totals, hits)]
                count += 1
            assert totals == [N*(K+1-j)+(K+1)*sum(x) for j in range(1, K+1)]
    return count


def tail(N, K, j, w):
    if j == 0:
        return F(1)
    if j > K:
        return F(0)
    z = (1 + F(w, N) - F(j, K+1))/2
    # Depth two, root OR of four independent two-leaf ANDs.
    return 1 - (1-z*z)**4


def quantiles():
    tested = 0
    for N, K in product((4, 9, 19), (1, 3, 7)):
        table = [[tail(N, K, j, w) for w in range(N+1)] for j in range(K+2)]
        levels = sorted(set(u for row in table for u in row))
        for u in levels[1:]:
            cuts = [next((w for w, p in enumerate(row) if u <= p), N+1)
                    for row in table]
            assert cuts == sorted(cuts) and cuts[0] == 0 and cuts[-1] == N+1
            for w in range(N+1):
                synthetic = sum(u <= row[w] for row in table)-1
                for t in range(K+1):
                    for strict in (0, 1):
                        assert (t+strict <= synthetic) == (w >= cuts[t+strict])
                        tested += 1
        for w in range(N+1):
            p = [table[t][w]-table[t+1][w] for t in range(K+1)]
            assert all(s > 0 for s in p)
            assert sum(p[t]*(table[t][w]+table[t+1][w]) for t in range(K+1)) == 1
            for j in range(1, K+1):
                if w < N:
                    assert table[j][w+1] > table[j][w]
                if 1 <= w < N-2 and N > 3*(K+1):
                    assert table[j-1][w-1] > table[j][w+2]
    return tested


if __name__ == "__main__":
    print("binary intervals", nested())
    print("ordered leaf outcomes", check_leaves())
    print("threshold checks", quantiles())
