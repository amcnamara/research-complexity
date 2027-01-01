"""Exact controls for the direct mixture argument, no external comparison input."""
from itertools import combinations, combinations_with_replacement, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def subsets(k):
    return [set(j) for h in range(k+1) for j in combinations(range(k), h)]


def cover():
    # Condition on avoiding each ambiguous threshold and on the required ones.
    k, r = 6, 2
    count = 0
    for j in combinations_with_replacement(range(k), k):
        if not k*(r-1) <= sum(j) <= k*r:
            continue
        for S in subsets(k):
            if sum(j[i] for i in S) > 2*k:
                continue
            # a[t] counts threshold vectors with exactly t selected positions
            a = [1]
            for i, z in enumerate(j):
                b = [0] * (len(a)+1)
                for t, v in enumerate(a):
                    if i not in S:
                        b[t] += v*(z+1)
                    b[t+1] += v*(k-z)
                a = b
            assert sum(a[:2*r+5])*9*k**4 >= (k+2)**k
            assert sum(i*v for i, v in enumerate(a)) <= (2*r+4)*sum(a)
            count += 1
    # Nonvacuous length cap, even at endpoint classes.
    for r in (5, 8, 17, 47):
        k = 3*r
        for j in ([k-1]*r+[0]*(2*r), [r]*k, [k-2]*r+[1]*(2*r)):
            for S in [set(), {0, 1}, set(range(r, k))]:
                if sum(j[i] for i in S) > 2*k:
                    continue
                a = [1]
                for i, z in enumerate(j):
                    b = [0]*(len(a)+1)
                    for t, v in enumerate(a):
                        if i not in S:
                            b[t] += v*(z+1)
                        b[t+1] += v*(k-z)
                    a = b
                assert sum(a[:2*r+5])*9*k**4 >= (k+2)**k
                count += 1
    print("cover classes", count)


def loss_and_deletions():
    # All integer rows below are scaled by total t.
    checks = fractional = ties = 0
    for r in (2, 3, 4):
        k = 3*r
        A = [set(range(i, i+r)) for i in range(2*r+1)]
        for weights in ([1]+[0]*(2*r), [1]*len(A),
                        [10**16]+[1]*(2*r), [k-1, 1]+[0]*(2*r-1)):
            t = sum(weights)
            p = [sum(v for a, v in zip(A, weights) if i in a) for i in range(k)]
            e = {(i,j):sum(v for a, v in zip(A, weights) if {i,j} <= a)
                 for i,j in combinations(range(k), 2)}
            assert sum(p) == t*r and sum(e.values()) == t*comb(r, 2)
            for i in range(k):
                z = k*p[i]
                j = min(k-1, z//t)
                R = [max(0, h*t-z) for h in range(k+2)]
                f = [0]+[b-a for a,b in zip(R, R[1:])]
                assert all(v == 0 for v in f[:j+1])
                assert all(v == t for v in f[j+2:])
                assert 0 <= f[j+1] <= t
                fractional += 0 < f[j+1] < t
                assert sum(R[1:k+1]) == max(a*(2*k+1-a)//2*t-z*a for a in range(k+1))
                ties += z%t == 0 and z > 0
            losses = {}
            for S in subsets(k):
                u = sum(p[i] for i in S)
                l = t-u+sum(e[i,j] for i,j in combinations(sorted(S),2))
                assert l == sum(v*g(len(a&S)) for a,v in zip(A, weights)) >= 0
                losses[frozenset(S)] = l
                assert sum(losses[frozenset(S-{i})] for i in S) == (len(S)-2)*l+2*t-u
                checks += 1
    assert fractional > 0 and ties > 0
    print("deletions", checks, "fractional ramps", fractional, "grid ties", ties)


def transitions():
    # Two threshold choices at every position, including different truncations.
    k, m = 6, 4
    size = 0
    for bits in product([0, 1], repeat=k):
        ranks = [min(m, sum(bits[:i])) for i in range(k+1)]
        match = {(i, ranks[i]) for i in range(k) if ranks[i+1] > ranks[i]}
        for W in subsets(m):
            S = {i for i, t in match if t in W}
            for A in combinations(range(k), 2):
                J = {t for i, t in match if i in A}
                assert g(len(W&J)) == g(len(S&set(A)))
                size += 1
    # A unit flow with nonzero error. Check the union bound on paths.
    for v in product([0, 1], repeat=k):
        for w in product([0, 1], repeat=k):
            err = sum(abs(x-y) for x,y in zip(v,w))
            assert (v != w) <= err
    print("position entries", size)


def fixed_fiber():
    count = 0
    for r in (2, 3, 4):
        m = 2*r-2
        B = set(range(m+2, 3*r))
        base = {m} | (B-{m+2})
        # Exchange with m+3 while retaining m, then undo the resulting filler swap.
        steps = [(base, (base-{m+3})|{j}) for j in range(m+2) if j != m]
        steps += [(base, (base-{i})|{m+2}) for i in B if i != m+2]
        tight = {frozenset(a) for ab in steps for a in ab}
        for T in tight:
            assert len(T) == r and 1 <= len(T & set(range(m+2))) <= 2 and m in T
        # Differences span the entire mass-zero hyperplane by a connected tree.
        reached = {m+3}
        edges = [a ^ b for a,b in steps]
        # The first pin can also be exchanged with the second.
        edges += [{m, m+1}]
        assert len((base-{m})|{m+1}) == r
        for _ in range(3*r):
            for pair in edges:
                if pair & reached:
                    reached.update(pair)
        assert len(reached) == 3*r
        for A in subsets(m):
            for W in subsets(m):
                if len(A) <= r:
                    mask = A | set(sorted(B)[:r-len(A)])
                    assert g(len(mask & (W|{m,m+1}))) == g(len(A&W))
                elif len(W) > r:
                    s = m-len(A|W)
                    q = len(A)+len(W)-m
                    assert q > 0 and g(len(A&W)) == g(q)+(q-1)*s+comb(s,2)
                count += 1
    print("fiber table entries", count)



def boundary_control():
    # Supplemental pair point only. A three-set has mass 2-eta.
    # k=15 and r=5
    tests = 0
    for den in (100, 10000, 10**14):
        t = den*396
        a = (2*t-396)//3
        b = (3*t+396)//12
        c = 2*a-t
        d = (4*a-2*c)//12
        f = (4*b-3*d)//11
        assert min(c,d,f)>0 and 4*a == 2*c+12*d and 4*b == 3*d+11*f
        for i in range(4):
            for j in range(13):
                E = t-i*a-j*b+comb(i,2)*c+i*j*d+comb(j,2)*f
                assert (E<0) == (i==3 and j==0)
                tests += comb(3,i)*comb(12,j)
    print("sharp cutoff words by orbits", tests)

if __name__ == "__main__":
    cover()
    loss_and_deletions()
    transitions()
    fixed_fiber()
    boundary_control()
