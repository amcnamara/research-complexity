"""Three-site singular posterior, prefix restoration and exact cost checks."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod

T = range(3)
U = (F(1, 3),)*3
D = [[F(1 if a == b else 4, 9) for b in T] for a in T]
H = [[F(2 if a == b else 17, 36) for b in T] for a in T]


def tv(p, q):
    return sum(abs(p[i]-q[i]) for i in T)/2


def apply(p, kernel):
    return [sum(p[i]*kernel[i][j] for i in T) for j in T]


def repair(alpha, beta):
    # Generate a provisional word by H and couple its letter to beta.
    m = apply(alpha, H)
    d = tv(m, beta)
    if not d:
        return H, d
    loss = [max(F(0), (m[i]-beta[i])/m[i]) for i in T]
    dest = [max(F(0), (beta[i]-m[i])/d) for i in T]
    K = []
    expected = F(0)
    for i in T:
        c = sum(H[i][j]*loss[j] for j in T)
        row = [H[i][j]*(1-loss[j])+c*dest[j] for j in T]
        assert min(row) >= 0 and sum(row) == 1 and tv(row, H[i]) == c
        assert c <= 18*d
        chi = sum((row[j]-H[i][j])**2/H[i][j] for j in T)
        assert 2*chi <= 1296*d*c
        expected += alpha[i]*c
        K.append(row)
    assert expected == d and apply(alpha, K) == list(beta)
    return K, d


def marginal(P, j):
    result = defaultdict(F)
    for k, p in P.items():
        result[k[j]] += p
    return dict(result)


def transitions(p, i):
    rows = defaultdict(lambda: [F(0)]*3)
    for word, wt in p.items():
        rows[word[:i]][word[i]] += wt
    return {k:[v/sum(row) for v in row] for k, row in rows.items()}


def recouple(Q, k):
    A, B = marginal(Q, 0), marginal(Q, 1)
    J = {((), ()): F(1)}
    for i in range(k):
        left, right = transitions(A, i), transitions(B, i)
        old = defaultdict(lambda: defaultdict(F))
        for (v, w), weight in Q.items():
            old[v[:i], w[:i]][v[i], w[i]] += weight
        error = F(0)
        for cells in old.values():
            tot = sum(cells.values())
            p = [marginal(cells, 0).get(a,F(0))/tot for a in T]
            q = [marginal(cells, 1).get(a,F(0))/tot for a in T]
            r = sum(abs(cells[a,b]/tot-q[b]*D[b][a]) for a,b in product(T, repeat=2))/2
            s = sum(abs(cells[a,b]/tot-p[a]*D[a][b]) for a,b in product(T, repeat=2))/2
            assert tv(p,U)**2+tv(q,U)**2 <= F(9,2)*(r*r+s*s)
            error += tot*(r*r+s*s)
        new = {}
        cost = F(0)
        for (v, w), wt in J.items():
            alpha, beta = left[v], right[w]
            K, d = repair(alpha, beta)
            cost += wt*d*d
            for a, b in product(T, repeat=2):
                if alpha[a]*K[a][b]:
                    new[v+(a,), w+(b,)] = wt*alpha[a]*K[a][b]
        assert cost <= 9*error
        J = new
    assert marginal(J, 0) == A and marginal(J, 1) == B
    return J


def control():
    words = list(product(T, repeat=3))
    # Only ten input words occur. A perturbation breaks the parity symmetry.
    weights = {x:(1+x[0]+2*x[2])*10**12 for x in words if sum(x)%3 == 0}
    weights[0,0,1] = 1
    law = defaultdict(lambda: defaultdict(F))
    absent = rejected = accepted = 0
    for y in product(range(6),repeat=3):
        noisy = [j for j in T if y[j] >= 3]
        w = tuple(y[i]-3 for i in noisy)
        c = tuple(min(i,3) for i in y)
        post = {x:m*prod(F(a == b) if b < 3 else F(8 if a == b-3 else 5,18)
                         for a,b in zip(x,y)) for x,m in weights.items()}
        total = sum(post.values())
        if not total:
            absent += 1
            continue
        valid = lambda x,z: all(a != b for a,b in zip(x,z))
        # Clipping for the validity payoff with L=1.25.
        best = max(sum(m for x,m in post.items() if valid(x,z)) for z in words)
        if 5*best >= 4*total:
            rejected += 1
            continue
        accepted += 1
        for x,m in weights.items():
            if not post[x]:
                continue
            for z in words:
                if valid(x,z):
                    v = tuple(z[i] for i in noisy)
                    law[c][(x,z,v),w] += m*prod(D[a][b] for a,b in zip(v,w))
    assert absent and accepted and rejected
    old = new = 0
    sliced = changed = 0
    for c, cells in law.items():
        Q = defaultdict(F)
        total = sum(cells.values())
        for ((x,z,v),w),wt in cells.items():
            Q[v,w] += wt/total
        J = recouple(Q,c.count(3))
        sliced += len(marginal(Q,1)) < 3**c.count(3)
        changed += J != Q
        S = marginal(cells,0)
        V = marginal(Q,0)
        restored = {}
        for (v,w),wt in J.items():
            for s,m in S.items():
                if v == s[2]:
                    restored[s,w] = wt*m/V[v]
        assert marginal(restored,0) == S
        assert marginal(restored,1) == marginal(cells,1)
        assert all(valid(x,z) for ((x,z,v),w) in restored)
        old += len(cells)
        new += len(restored)
    assert sliced and changed
    print("sliced and changed groups",sliced,changed)
    print("absent, clipped, retained observations",absent,rejected,accepted)
    print("groups, original cells, restored cells",len(law),old,new)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    grid = [(F(a,6),F(b,6),F(6-a-b,6)) for a in range(7) for b in range(7-a)]
    for p,q in product(grid, repeat=2):
        repair(p,q)
    print("local marginal pairs",len(grid)**2)
    control()
