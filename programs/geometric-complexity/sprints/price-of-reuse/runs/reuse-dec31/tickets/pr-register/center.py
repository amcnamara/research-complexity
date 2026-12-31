"""Center the perturbation on component words and test both signed sizes."""
from fractions import Fraction as F
from itertools import combinations, product

from vandermonde import d, m, k, t, r, M, L, K, P, V, read, powers, indices, dot

assert (d, k) == (12, 2)
components = [(set(a),set()) for b in range(3) for a in combinations(range(d),b)]
components += [(set(a),{j}) for b in range(2) for a in combinations(range(d),b) for j in powers]
N = len(components)
Z = [[F(0)]*8+[F(k0),F(k1),F(k0,2),F(k1,2)] for k0,k1 in K]
L2 = max(sum(L[i][j]**2 for i in indices) for j in powers)


def verify_word_averages(h, end, amp, J):
    cols = [[] for i in indices]
    for x,y in components:
        probes = read(P[h],x,y,len(end & x))
        for i in indices:
            noise = sum(Z[i][q] for q in x)*len(y)-F(m,N)*sum(Z[i])
            val = dot(L[i],probes)+amp*noise
            assert J-abs(val) >= 2/min(row[i] for row in M)
            cols[i].append(val)
        for j in powers:
            assert dot(M[j],[col[-1] for col in cols]) == probes[j]
    return tuple((J+sum(col)/N,J-sum(col)/N) for col in cols)


def signed(h, end, j, amp):
    x = [int(q in P[h])-int(q in end) for q in range(d)]
    diff = [[-L[i][j]*x[q]+amp*Z[i][q] for q in range(d)] for i in indices]
    for q in range(d):
        for p in powers:
            assert -dot(M[p],[row[q] for row in diff]) == x[q]*(p == j)
    return [dot(v,v) for v in diff]


def replay():
    small, large, J = 10**4, 10**18, 10**25
    pairs = 0
    for x,y in product((-1,0,1),repeat=2):
        if x or y:
            assert abs(x-2*y) >= 1
            pairs += 1
    tests = 0
    for h in range(t):
        ends = [V[h]|{8+j} for j in powers]
        sizes = {}
        for end in [V[h]]+ends:
            means = [verify_word_averages(h,end,g,J) for g in (small,large)]
            assert means[0] == means[1]
            tests += 2*r
        for g in (small,large):
            # An upper bound for the small instance from the exact shared decoder.
            adaptive = [signed(h,ends[j],j,g) for j in powers]
            common = [signed(h,V[h],j,g) for j in powers]
            R2 = [sum(v[i] for v in adaptive) for i in indices]
            F2 = [sum(v[i] for v in common) for i in indices]
            matrix = [sum(M[j][i]**2 for j in powers) for i in indices]
            upper = dot(matrix,R2)/(m*d)
            # For each payload the scalar signal has magnitude at least 1/4.
            lower = min(R2)/(16*d*L2)
            assert 0 < lower <= upper
            basic = [matrix[i]*F2[i] for i in indices]
            # Deleting the largest terms gives the minimum surviving sum.
            sizes[g] = lower, upper, sum(sorted(basic)[:r-m//2])/(m*d), sum(basic)/(m*d)
        assert sizes[large][0] > 10**6 * sizes[small][1]
        assert sizes[large][2] > 10**6 * sizes[small][3]
    print(N, "components per end,", tests, "unchanged means,", pairs, "separating bit pairs")
    print("Both cost ratios exceed 10^6 in each of",t,"stages")


if __name__ == "__main__":
    replay()
