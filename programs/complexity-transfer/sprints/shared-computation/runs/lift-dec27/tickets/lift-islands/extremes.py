"""Finite tests of deterministic placement bounds and the comb example."""
from collections import Counter


def windows(n, h):
    return [{(x+i, t+j) for j in range(h) for i in range(j+1)}
            for t in range(n-h+1) for x in range(t+1)]


def incidence(n):
    N = n*(n+1)//2
    for h in range(1, n//2 + 1):
        triangles = windows(n, h)
        assert len(triangles)*4 >= N
        occurrences = Counter(v for S in triangles for v in S)
        assert max(occurrences.values()) <= h*(h+1)//2
        assert len(occurrences) == N
    return n//2


def spacing(n):
    N = n*(n+1)//2
    for s in range(N+1):
        k = min(n+1, N//(s+1)+1)
        groups = [0]*k
        for t in range(n):
            groups[t % k] += t+1
        assert min(groups) <= s
        assert k*(s+n) <= 6*N
    return N+1


def comb(n):
    m = n//12
    T = {(i, t) for t in range(n) for i in range(min(t, 2*m)+1)
         if i == t or i % 2 == 0}
    reach = {(0, 0)}
    for t in range(n):
        for i in range(t+1):
            if (i, t) not in T:
                continue
            assert (i, t) in reach
            kids = T & {(i, t+1), (i+1, t+1)}
            if i < t:
                assert kids == ({(i, t+1)} if t+1 < n else set())
            else:
                assert ((i+1, t+1) in kids) == (i < 2*m)
                assert ((i, t+1) in kids) == (i % 2 == 0)
            reach.update(kids)
    a, b = (n+1)//3, 2*(n-1)//3
    assert {v for v in T if a <= v[1] <= b} == {
        (2*j, t) for j in range(m+1) for t in range(a, b+1)}


def walks():
    count = 0
    for n in range(1, 15):
        for bits in range(1, 1 << n, 2):
            lo, hi = 0, n
            reads = 0
            while hi > lo+1:
                mid = (lo+hi)//2
                if bits >> mid & 1:
                    lo = mid
                else:
                    hi = mid
                reads += 1
            assert bits >> lo & 3 == 1
            assert reads <= (n-1).bit_length()
            count += 1
    return count


if __name__ == "__main__":
    print("translation counts:", sum(incidence(n) for n in range(1, 37)))
    print("spacing budgets:", sum(spacing(n) for n in range(1, 101)))
    for size in range(12, 181):
        comb(size)
    print("comb placements:", 181-12)
    print("transition tests:", walks())
