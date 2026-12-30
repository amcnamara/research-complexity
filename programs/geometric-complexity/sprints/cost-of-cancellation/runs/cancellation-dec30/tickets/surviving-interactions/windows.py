"""Small exact replay of (29) with overlapping, unequal lookback intervals."""
from itertools import combinations, product
from check import reduce_rows


def contains(a, b):
    # Rows of b should be in the row span of a.
    if not b:
        return True
    n = len(b[0])
    return len(reduce_rows(a, n)[1]) == len(reduce_rows(a+b, n)[1])


def cost(Z, E, active):
    # For the tiny fixed matrices here compare possible common source sets.
    z = list(zip(*Z))
    e = list(zip(*E))
    for h in range(len(active)+1):
        for P in combinations(active, h):
            if contains([z[j] for j in P], e):
                return P
    raise AssertionError("no joint representation")


def example():
    n, k = 8, 3
    N = [[(2*i+3*j+1) % 7-3 if j<i else 0 for j in range(n)] for i in range(n)]
    L = [[(3*i+s) % 5-2 for s in range(3)] for i in range(n)]
    ends = (4,6,7)
    free = sorted(set(range(n))-set(ends))
    tests = strict = absent = 0
    for word in product((0,1), repeat=len(free)):
        active = [i for i,b in zip(free, word) if b]
        S = []
        for i in range(n):
            S.append([a+sum(N[i][j]*S[j][s] for j in active if j<i)
                      for s,a in enumerate(L[i])])
        for lengths in product(range(1,k+1), repeat=len(ends)):
            Z, E, F = [], [], []
            for g,length in zip(ends,lengths):
                start = g+1-length
                v = [int(i==g) for i in range(n)]
                for i in reversed(range(start,g+1)):
                    for j in active:
                        if start <= j < i:
                            v[j] += v[i]*N[i][j]
                z = [sum(v[i]*N[i][j] for i in range(n)) if j in active and j<start
                     else 0 for j in range(n)]
                f = [sum(v[i]*L[i][h] for i in range(n)) for h in range(3)]
                e = [sum(z[i]*S[i][h] for i in range(n)) for h in range(3)]
                assert [x+y for x,y in zip(e,f)] == S[g]
                Z.append(z)
                E.append(e)
                F.append(f)
            P = cost(Z, E, active)
            r = len(reduce_rows(Z, n)[1])
            assert len(reduce_rows(E, 3)[1]) <= len(P) <= r
            strict += int(len(P) < r)
            absent += int(len(P) == 0)
            for g,f,z in zip(ends,F,Z):
                hi = g//k*k
                A = range(max(0,hi-k),min(n,hi+k))
                space = [L[i]+[N[i][j] for j in P] for i in A]
                space += [[0]*3+[int(j==i) for j in P] for i in P if i in A]
                assert contains(space,[f+[z[j] for j in P]])
            tests += 1
    print("word and interval choices, strict savings over rank Z, zero costs",
          tests, strict, absent)


if __name__ == "__main__":
    example()
    # One common raw direction can still require every loading column.
    assert len(cost([[1,0,0],[0,1,0],[0,0,1]], [[1],[1],[1]], range(3))) == 3

    # Two opposite scalar slopes in the second equation cancel.
    assert cost([[1,0,0],[0,1,1]], [[1],[0]], range(3)) == (0,)
