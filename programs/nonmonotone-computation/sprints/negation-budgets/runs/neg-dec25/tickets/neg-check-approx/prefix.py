"""Independent tests of the whole-row landing law and displacement series."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial, perm, prod


def rows(M, t, s, m, a, wins):
    """Keep ordered mark identities AND the responses of each unmarked label.

    Choose the actual labels in the prefix and suffix. Then assign distinct
    original vertices to the remaining labels by all ordered injections.
    No hypergeometric likelihood is used to construct this table.
    """
    counts = Counter()
    high = (1 << t)-1
    for prefix in combinations(range(t,m),a):
        rest = [u for u in range(t,m) if u not in prefix]
        for later in combinations(rest,m-s):
            free = [u for u in rest if u not in later]
            for image in permutations(range(M), s-a):
                marks = image[:t]
                seen = [high if u in prefix else 0 for u in range(t,m)]
                for label,v in zip(free,image[t:]):
                    seen[label-t] = sum(1 << h for h,w in enumerate(marks) if wins(v,w))
                counts[marks, tuple(seen)] += 1
    den = (factorial(m)//(factorial(a)*factorial(m-s)*factorial(s-a))) * perm(M,s-a)
    assert Q(counts.total(),den) == Q(perm(s-a,t),perm(m,t))
    return {key:Q(amount,den) for key,amount in counts.items()}


def verify_rows():
    seen = shared = side = 0
    for M,t,s,m in ((5,1,3,5),(6,2,4,6),(7,3,5,7),(8,2,4,6)):
        order = lambda v,w: v < w
        def perturbed(v,w):
            return (v<w) != ((7*min(v,w)+9*max(v,w))%5 <= 1)
        for win in (order, perturbed):
            base = rows(M,t,s,m,0,win)
            for a in (1,2):
                moved = rows(M,t,s,m,a,win)
                for key in base.keys() | moved.keys():
                    marks, obs = key
                    D = sum(all(win(v,u) for u in marks) for v in range(M) if v not in marks)
                    w = obs.count((1 << t)-1)
                    seen += 1
                    if a <= w <= D:
                        assert key in base and key in moved
                        ratio = prod(Q((M-s+1+j)*(w-j), (s-j)*(D-w+1+j))
                                     for j in range(a))
                        assert moved[key] == ratio*base[key]
                        shared += 1
                    else:
                        assert (key in base) != (key in moved)
                        side += 1
    print("complete rows including landing, common, one-sided", seen,shared,side)


def factors(M,s,D,w,j):
    p = Q(s,M)
    e = w-p*D
    return Q(j+1,M-s), (e-j)/(p*D), -Q(j,s), (1+j-e)/((1-p)*D)


def advance(old, u, v, x, y):
    # Formal power series in a marker z with two numerator and denominator
    # factors. Coefficients are exact. Use ascending order for division.
    a = list(old)
    for num in (u,v):
        for i in range(len(a)-1,0,-1):
            a[i] += num*a[i-1]
    for den in (x,y):
        for i in range(1,len(a)):
            a[i] -= den*a[i-1]
    return a


def verify_series():
    count = tests = 0
    for h in (1,2,3,4):
        nodes = [1] + [96*j for j in range(1,2*h+1)]
        weights = {a:prod(Q(b,b-a) for b in nodes if b!=a) for a in nodes}
        assert sum(weights.values()) == 1 and sum(map(abs,weights.values())) < 2
        for power in range(2*h+1):
            assert sum(weights[a]*comb(a,power) for a in nodes)==int(power==0)
        for M,s,D,w in ((10**12,10**11,10**9,10**8+10**5),
                        (2**52,2**51,2**48,2**47-2**30),
                        (3*10**9,10**9,3*10**6,10**6)):
            vectors = [[Q(1)] + [Q(0)]*h]
            for j in range(max(nodes)):
                vectors.append(advance(vectors[-1],*factors(M,s,D,w,j)))
            for r in range(h+1):
                diffs = [row[r] for row in vectors[:2*h+5]]
                for _ in range(2*r+1):
                    diffs = [v-u for u,v in zip(diffs,diffs[1:])]
                assert diffs and not any(diffs)
                value = sum(weights[a]*vectors[a][r] for a in nodes)
                assert value == int(r == 0)
                count += 1
            tests += len(vectors)
    print("truncated products, binomial-degree and interpolation tests",tests,count)


def parameters():
    for k in range(1,20):
        q = k+1
        K = 2*q
        b = (2*K+1)*2**(K-1)
        J = K+b
        H = b+J+K+1
        R = H+K*(b+2)
        C = 2*(K*(R+1)+2*q+2)
        assert K+1 <= J and C > K*(H+K*(b+2)+1)
        if k == 2:
            assert (J,C,C+2)==(422,40264,40266)
    print("parameter cases",k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify_rows()
    verify_series()
    parameters()
