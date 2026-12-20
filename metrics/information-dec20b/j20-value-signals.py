"""Exact controls for Hamming cells and normalized permutation kernels."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, perm, prod


def complete(n, d):
    """An assigned pattern of complete blocks containing at least one zero."""
    cases = 0
    S = 2**d - 1
    q = F(1, S+1)
    for L in range(1, min(3, n)+1):
        by = {}
        for x in product(range(2), repeat=n*d):
            k = sum(all(x[i:i+d]) for i in range(0,n*d,d))
            if k < n and not all(x[:L*d]):
                key = x[:L*d],k
                by.setdefault(key, []).append(sum(x))
        for u in product(range(2),repeat=d*L):
            if all(u):
                continue
            j = sum(all(u[i:i+d]) for i in range(0,L*d,d))
            for k in range(n):
                for v in (F(1), F(5,4), F(3,5)):
                    R = ((1+v)**d-v**d)/S
                    z = v**d/R
                    direct = sum(v**h for h in by.get((u,k),[]))
                    direct *= n*(1-q)/(n-k)/(comb(n,k)*S**(n-k))
                    predicted = (n*(1-q)*perm(k,j)*perm(n-k-1,L-j-1)
                                 /perm(n,L)/S**(L-j)*v**sum(u)*R**(n-L)*z**(k-j))
                    assert direct == predicted
                    cases += 1
    return cases


def configurations(n, a):
    return [tuple(int(i in s) for i in range(n)) for s in combinations(range(n),a)]


def pair_lists(ones, zeros, k):
    return [tuple(zip(a,b)) for a in permutations(ones,k) for b in permutations(zeros,k)]


def difference(y,pairs):
    return prod(y[i]-y[j] for i,j in pairs)


def slice_checks(n,a):
    """Check projection normalizations, exact traces and the orbit second moment."""
    words = configurations(n,a)
    t = len(words)
    p = [int(x[0]==x[1] and x[2]==0) for x in words]
    p = [F(u,sum(p)) for u in p]
    phi = []
    ds = []
    for k in range(min(a,n-a)+1):
        ds.append(comb(n,k)-(comb(n,k-1) if k else 0))
        rows = []
        for x in words:
            pairs = pair_lists([i for i in range(n) if x[i]],
                               [i for i in range(n) if not x[i]],k)
            rows.append([F(sum(difference(y,b) for b in pairs),len(pairs)) for y in words])
        phi.append(rows)
    energy = [sum(p[i]*p[j]*mat[i][j] for i in range(t) for j in range(t)) for mat in phi]
    cases = 0
    for i,j in product(range(t),repeat=2):
        assert sum(d*b[i][j] for d,b in zip(ds,phi)) == t*(i==j)
        cases += 1
    for freq in range(1,n+1):
        g = [int(any(x[:freq])) for x in words]
        center = F(sum(g),t)
        values = dict(zip(words,g))
        measurements = [sum(z*values[tuple(x[i] for i in pi)] for x,z in zip(words,p))
                        for pi in permutations(range(n))]
        var = sum((v-center)**2 for v in measurements)/len(measurements)
        trace = sum(ds[k]*energy[k]*sum(g[i]*g[j]*phi[k][i][j]
                    for i in range(t) for j in range(t))/t**2 for k in range(1,len(ds)))
        assert var == trace <= max(energy[1:])
        cases += 1
    return cases


def untouched():
    words = configurations(8,4)
    cases = 0
    for L in (1,2,3):
        left = tuple(zip(range(L),range(4,4+L)))
        values = [difference(x,left) for x in words]
        for right in pair_lists(range(4),range(4,8),L):
            touched = {i for p in right for i in p}
            if any(i not in touched and j not in touched for i,j in left):
                assert sum(v*difference(x,right) for x,v in zip(words,values)) == 0
                cases += 1
    return cases


if __name__ == "__main__":
    print("complete patterns",sum(complete(*p) for p in [(4,2),(3,3),(3,2)]))
    print("orbit",sum(slice_checks(*p) for p in [(5,2),(6,2),(6,3)]))
    print("untouched pairs",untouched())
