"""Exact integer stress tests. Price units are 1/8, mass units 1/9."""
from itertools import combinations
from random import Random

RNG = Random(174502)


def guard_checks():
    points = ties = tests = 0
    for p, L in ((2, 1), (2, 2), (3, 2), (4, 2), (5, 3)):
        h, N = p//L, 2**L
        M, C = p*p*N+1, 2*h*L*p+L+2
        n = 2*p+h*L
        labels = list(combinations(range(n), 2)) + [(i, i) for i in range(n)]
        def price(w, i, j):
            return w[tuple(sorted((i, j)))]
        def z(u, d):
            return 2*p+u*L+d
        for trial in range(220):
            I = range(RNG.randrange(0, p, h), p)
            I = I[:h]
            E = {(i, j) for i in I for j in range(p) if RNG.randrange(4)}
            q = {e: RNG.randrange(N) for e in E}
            A = {(i, j): RNG.randrange(N) for i in range(p) for j in range(p)}
            if trial % 3 == 0:
                A.update(q)
            w = dict.fromkeys(labels, 0)
            for i in range(p):
                w[i, i] = w[i+p, i+p] = -8*M*C
                for j in range(i+1, p):
                    w[i, j] = w[i+p, j+p] = -24*M*C
                for j in range(p):
                    cost = C*((i,j) not in E) + q.get((i,j), 0).bit_count()
                    w[i, p+j] = 8*(A[i,j]+2*M*C-M*cost)
            for u in range(h):
                for d in range(L):
                    k = z(u,d)
                    w[k,k] = -8*(M*(3 if u < len(I) else 1) + (1 << d))
                    if u < len(I):
                        i = I[u]
                        w[i,k] = 16*M
                        for j in range(p):
                            w[p+j,k] = 16*M*((q.get((i,j), 0) >> d) & 1)
            if trial % 2:
                w[RNG.choice(labels)] += RNG.choice((-1, 1))
            # Compute the values seen by the shared gates on this region.
            gate = {(-1,-1): 0}
            for u in range(h):
                for j in range(p):
                    digits = [z(u,d) for d in range(L) if price(w, p+j, z(u,d)) >= 8*M]
                    base = sum(w[k,k]+price(w,p+j,k) for k in digits)
                    base += sum(w[k,l] for k,l in combinations(digits, 2))
                    base += sum(price(w,i,k) for i in range(u,p,h) for k in digits
                                if price(w,i,z(u,0)) >= 8*M)
                    for i in range(u,p,h):
                        permitted = price(w,i,p+j) >= 12*M*C
                        assert permitted == ((i,j) in E)
                        if permitted:
                            gate[i,j] = w[i,i]+w[p+j,p+j]+w[i,p+j]+base
            def value(indices):
                return sum(w[i,j] for i in indices for j in indices if i <= j)
            for (i,j), a in q.items():
                positions = [i, p+j] + [z(i%h,d) for d in range(L) if a >> d & 1]
                assert value(positions) == gate[i,j]
            best = max(gate.values())
            wins = sum(v == best for v in gate.values())
            if p <= 3:
                scores = [value([i for i in range(n) if bits >> i & 1])
                          for bits in range(1 << n)]
                assert max(scores) == best and scores.count(best) == wins
                points += len(scores)
            ties += wins > 1
            tests += 1
    return tests, points, ties


def fractional_checks():
    # One bank. Good edge masses g, unwanted masses b, off-bank mass
    # off. Two digit tables deliberately choose independent endpoints
    # of their allowed marginal intervals. Include an empty alternative.
    count = exact = 0
    for _ in range(16000):
        scale = 9
        g, b, off = [], [], []
        bucket = [RNG.randrange(3) for _ in range(scale)]
        for j in range(3):
            row = [RNG.randrange(3) for u in bucket if u == j]
            g.append(row.count(0))
            b.append(row.count(1))
            off.append(row.count(2))
        if count % 8 == 0:
            g = [g[j]+b[j]+off[j] for j in range(3)]
            b = off = [0]*3
        W, truth = [], []
        delta = miss = T = leak = 0
        for d in range(2):
            q = [RNG.randrange(2) for j in range(3)]
            ref = [q[j]*g[j] for j in range(3)]
            w = [RNG.randint(0, g[j]+b[j]) for j in range(3)]
            if count % 8 == 0:
                w = ref
            extra = [RNG.randint(0,t) for t in off]
            y = [w[j]+extra[j] for j in range(3)]
            # Allocate the matched mass independently on the left.
            x = RNG.randint(max(0, sum(w)-sum(b)), min(sum(w), sum(g)))
            z = sum(y)
            error = sum(y[j] if not q[j] else max(0,g[j]-y[j]) for j in range(3))
            local = z+2*(z-x)+sum(q[j]*(g[j]-2*y[j]) for j in range(3))
            assert 2*(local+sum(b)) >= error+sum(extra)
            assert sum(abs(w[j]-ref[j]) for j in range(3)) <= error+sum(b)+2*sum(extra)
            W.append(w)
            truth.append(ref)
            delta += sum(extra)
            miss += error
            T += local
            leak += (sum(ref)-z)*(1 << d)
        budget = sum(b)+delta+miss
        exact += budget == 0
        lo = sum(max(0,W[0][j]+W[1][j]-g[j]-b[j]) for j in range(3))
        hi = sum(min(W[0][j], W[1][j]) for j in range(3))
        ideal = sum(min(truth[0][j], truth[1][j]) for j in range(3))
        assert max(abs(lo-delta-ideal), abs(hi+delta-ideal)) <= 5*budget
        M, C, N = 4*16+1, 2*2*2*4+4, 4
        assert 4*(N*sum(b)+leak-M*(C*sum(b)+T)) <= -M*budget
        count += 1
    return count, exact


if __name__ == "__main__":
    print("price tests, original words, ties", guard_checks())
    print("fractional tests, zero errors", fractional_checks())
