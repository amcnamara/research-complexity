"""Check (16)-(21a) on all half-grid labels, with the word basis for Q=0."""

from collections import Counter
from itertools import product
from columns import I, L, P, bits, combine, dot, labels, pairs, point, price, tight, words


def main():
    pts = {c: point(c) for c in words}
    rows = []
    for A, X in product(labels, product(product((1, 3), repeat=2), repeat=2)):
        w = price(A, X)
        T = {c: P-dot(w, pts[c]) for c in words}
        rows.append((A, X, w, T))

    checks = ties = signed = 0
    for B in product(product((0, 1, 2), repeat=2), repeat=2):
        # B is twice the label. Use the uniform mixture over its binary
        # completions. Each row-label marginal uses denominator four.
        g, vs = Counter(), {ij: Counter() for ij in pairs}
        for i, b in product(I, bits):
            num = (B[i][0] if b[0] else 2-B[i][0])*(B[i][1] if b[1] else 2-B[i][1])
            d0 = tight((b, b), i, bits[0])
            g[d0] += num
            for j in I:
                d1 = tight((b, b), i, (1-j, j))
                g[d1] += num
                vs[i, j][d1] += num
                vs[i, j][d0] -= num
        assert sum(g.values()) == 24
        center4 = combine(*((a, pts[c]) for c, a in g.items()))
        U = {}
        for ij, v in vs.items():
            assert all(abs(v[c]) <= g[c] for c in words)
            for sign in (1, -1):
                U[ij, sign] = {c: g[c]+sign*v[c] for c in g}
                assert min(U[ij, sign].values()) >= 0

        columns = {}
        for c in words:
            y, x, v = c
            u = sum(y)
            inherited8 = {d: sum((2+sign*y[i]*v[j])*z[d] for ((i, j), sign), z in U.items())
                          for d in g}
            assert all((inherited8[d] > 0) == (g[d] > 0) for d in g)
            coefficients2 = {}
            for a, j in pairs:
                z = [(2-B[i][a])*x[a]+B[i][a]*v[j] for i in I]
                if u:
                    split = [y[i]*(z[i]-2*x[a]*v[j]//u) for i in I]
                else:
                    split = [2*(1-x[a]*v[j]), 0]
                assert min(split) >= 0
                assert sum(split) == 2*(int(u == 0)-x[a]*v[j])+sum(y[i]*z[i] for i in I)
                coefficients2[a, j] = sum(split)
            columns[c] = ([(d, val) for d, val in inherited8.items() if val], coefficients2)

        for A, X, w, T in rows:
            center_loss4 = 24*P-dot(w, center4)
            assert center_loss4 == sum(g[c]*T[c] for c in g)
            for ((i, j), sign), z in U.items():
                change2 = sum((2*A[i][a]-B[i][a])*X[a][j] for a in I)
                assert sum(val*T[d] for d, val in z.items()) == center_loss4+2*sign*change2
                signed += 1
            box2 = L*sum(abs(2*A[i][a]-B[i][a])*sum(X[a]) for i, a in pairs)
            for c, (inherited8, coef2) in columns.items():
                y, x, v = c
                u = sum(y)
                base2 = 2*(P*(u-1)**2 - (sum(map(sum, X)) if not u else 0))
                base2 += sum(X[a][j]*coef2[a, j] for a, j in pairs)
                paid2 = sum(sum(X[a]) * ((2-B[i][a])*(L-y[i]*x[a]) if A[i][a] else
                                         B[i][a]*(L+y[i]*x[a])) for i, a in pairs)
                assert min(base2, paid2) >= 0
                exact8 = 8*T[c]+16*center_loss4+4*box2
                assert sum(z*T[d] for d, z in inherited8)+4*(base2+paid2) == exact8
                assert (exact8 == 0) == (box2 == 0 and T[c] == 0)
                ties += int(exact8 == 0)
                checks += 1
    print(f"{signed} signed probes, {checks} reconstructed slacks, {ties} ties")


if __name__ == "__main__":
    main()
