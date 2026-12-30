"""Exact small tests of the two-sided pivot and projected rank loss."""
from itertools import product
from random import Random
from check import reduce_rows

rng = Random(319)


def sub(x, y):
    return [a-b for a,b in zip(x, y, strict=True)]


def rank(rows):
    return len(reduce_rows(rows, len(rows[0]))[1]) if rows else 0


def mix(coeffs, rows, width):
    return [sum(a*r[i] for a,r in zip(coeffs, rows, strict=True)) for i in range(width)]


def test(t, p, q):
    d = t*(q-1)
    cols = list(product(range(p), range(q)))
    N = p*q+t*p+t*q
    cases = lost = extra = empty = 0
    for u in product(range(q+1), repeat=t*p):
        # Column j in Python corresponds to right label j+1.
        def indicator(i, l, j):
            return int(u[i*p+l] <= j)

        def weight(f, l, j, a):
            return f[l*q+j]+sum(f[p*q+i*p+l]*(1-a[i])+f[p*q+t*p+i*q+j]*a[i]
                                  for i in range(t))

        def W(f):
            return [weight(f, l, j, [indicator(i,l,j) for i in range(t)]) for l,j in cols]

        def J(f):
            c = f[p*q+t*p:]
            return [c[i*q+j]-c[i*q+j+1] for i in range(t) for j in range(q-1)]

        S = []
        for i,j in product(range(t), range(q-1)):
            v = [0]*N
            v[p*q+t*p+i*q+j] = 1
            v[:p*q] = [-x for x in W(v)]
            S.append(v)
        assert rank(list(map(W,S))) == 0 and rank(list(map(J,S))) == d
        for h in range(d+1):
            # Some older contributions are themselves invisible on W.
            rows = [[rng.randrange(-2,3) for _ in range(N)] for _ in range(h)]
            if h and sum(u)%2 == 0:
                rows[0] = S[-1]
            E = [mix([rng.randrange(-1,2) for _ in rows], rows, N) for _ in S]
            F = [sub(s,e) for s,e in zip(S,E)]
            joint = rank([W(e)+J(e) for e in E])
            mat = list(map(W, F))
            piv = reduce_rows(zip(*mat), d)[1]
            B = [F[i] for i in piv]
            m = len(B)
            assert m <= joint <= rank(E)
            lost += int(m < joint)
            empty += int(m == 0)
            A = [cols[j] for j in reduce_rows([mat[i] for i in piv], p*q)[1]]
            assert len(A) == m
            # Only the ranks of transitions within the chosen threshold lists
            # are supplied. No further part of the position table is read.
            lists = [[j for l0,j in A if l0 == l] for l in range(p)]
            offsets = [[sum(1-indicator(i,l,j) for j in lists[l])
                        for i in range(t)] for l in range(p)]

            def small(f):
                return [weight(f,l,j,[int(lists[l].index(j) >= s) for s in offsets[l]])
                        for l,j in A]

            # Reduce the supplied pivot restrictions and carry along raw rows.
            basis, ok = reduce_rows([small(b)+b for b in B],m)
            assert len(ok) == m
            raw = [v[m:] for v in basis]
            fixed = [sub(f,mix(small(f), raw, N)) for f in F]
            assert rank(list(map(W,fixed))) == 0
            achieved = rank(list(map(J,fixed)))
            assert achieved >= d-joint
            extra += int(achieved > d-joint)
            cases += 1
    print("t, p, q, cases, zero pivots, joint above weight rank, surplus directions",
          t, p, q, cases, empty, lost, extra)


if __name__ == "__main__":
    test(2, 2, 3)
    test(3, 2, 2)
