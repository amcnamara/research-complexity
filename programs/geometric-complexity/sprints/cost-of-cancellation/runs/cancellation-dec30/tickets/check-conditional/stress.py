"""Exact finite tests for the independent price-space and minor proofs."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def scale(k, v):
    return tuple(k*a for a in v)


def mix(weights, rows, n):
    return tuple(sum(w*r[i] for w, r in zip(weights, rows, strict=True))
                 for i in range(n))


def det(rows):
    """Tiny square matrices, including the empty determinant."""
    if not rows:
        return F(1)
    return sum((-1)**j * a * det([r[:j]+r[j+1:] for r in rows[1:]])
               for j, a in enumerate(rows[0]) if a)


def coeff(M, v):
    """Row coordinates by replacement."""
    d = det(M)
    return tuple(det(M[:i]+[v]+M[i+1:])/d for i in range(len(M)))


def gram(V):
    return [tuple(dot(x, y) for y in V) for x in V]


def basis(vecs):
    out = []
    for v in vecs:
        if det(gram(out+[v])):
            out.append(v)
    return out


def project(x, V):
    u = coeff(gram(V), tuple(dot(x, y) for y in V))
    return mix(u, V, len(x)), u


def restrict(x, J):
    return tuple(x[j] for j in J)


def test_rows(tag, make):
    D, t = 4, 2
    features = [(F(D), F(a), F(b)) for a, b in product(range(D), repeat=t)]
    rows = [make(a, b) for _, a, b in features]
    c, dim = len(rows[0]), len(features[0])
    P = dim - 1
    assert min(map(min, rows)) >= 0
    eta = F(1, 8*c*t)
    R = basis(rows)
    d = len(R)
    X = [features[rows.index(r)] for r in R]
    # Model the full relation as the span of the given graph of pairs.
    null = basis(sub(x, mix(project(f, R)[1], X, dim))
                 for f, x in zip(rows, features, strict=True))
    labels = defaultdict(list)
    for a, f in enumerate(rows):
        def score(J):
            val = abs(det([restrict(r, J) for r in R]))
            for j in J:
                if f[j]:
                    val /= f[j]
            return (sum(f[j] == 0 for j in J) if val else -1, val)

        J = max(combinations(range(c), d), key=score)
        base = [restrict(r, J) for r in R]
        U, V, Xlift = [], [], []
        for j in J:
            w = coeff(base, tuple(f[j] if j == k else F(0) for k in J))
            U.append(mix(w, R, c))
            assert all(abs(U[-1][i]) <= f[i] for i in range(c))
            x = mix(w, X, dim)
            Xlift.append(x)
            V.append(sub(x, project(x, null)[0]))
        assert mix([1]*d, U, c) == f
        assert sub(features[a], mix([1]*d, Xlift, dim)) == project(
            sub(features[a], mix([1]*d, Xlift, dim)), null)[0]

        def volume(I):
            return det(gram([V[i] for i in I])) / eta**(2*len(I))

        I = max((I for k in range(d+1) for I in combinations(range(d), k)), key=volume)
        assert volume(I) > 0
        for j in range(d):
            residual = sub(V[j], project(V[j], [V[i] for i in I if i != j])[0])
            if j in I:
                assert dot(residual, residual) >= eta**2
            else:
                assert dot(residual, residual) <= eta**2
        labels[J, I].append((a, [U[i] for i in I], [V[i] for i in I],
                             [Xlift[i] for i in I]))

    total = noisy = 0
    for group in labels.values():
        for (a, U, V, Xlift), (b, *_) in product(group, repeat=2):
            x = features[b]
            free = project(x, null)[0]
            visible, beta = project(x, V)
            y = tuple(s+t for s, t in zip(free, visible, strict=True))
            err = sub(x, y)
            assert dot(err, err) <= (c*eta)**2
            assert all(v*v*eta**2 <= dot(x, x) for v in beta)
            u = mix(beta, U, c)
            assert all(abs(u[i]) <= 16*c*c*t*P*D*rows[a][i] for i in range(c))
            rest = sub(y, mix(beta, Xlift, dim))
            assert rest == project(rest, null)[0]
            total += 1
            noisy += int(any(err))
    print(tag, "rank/null", d, len(null), "classes", len(labels),
          "ordered comparisons", total, "inexact projections", noisy)
    return noisy


def grid():
    points = list(product(range(2), repeat=3))
    tested = 0
    for n in range(5, 9):
        for X in combinations(points, n):
            for anchor in (X[0], X[-1]):
                for sign in (1, -1):
                    H = [tuple(a[j]-anchor[j]+F(sign*(-1)**(i*j+i+j), 12)
                               for j in range(3)) for i, a in enumerate(X)]
                    for x, y in combinations(range(n), 2):
                        assert max(map(abs, sub(sub(H[x], H[y]), sub(X[x], X[y])))) <= F(1, 6)
                    peak = F(1)
                    for k in (1, 2, 3):
                        nxt = max(abs(det([restrict(h, J) for h in R]))
                                  for R in combinations(H, k)
                                  for J in combinations(range(3), k))
                        assert peak <= 4*nxt
                        peak = nxt
                    tested += 1
    print("perturbed grids", tested)


def average():
    """Two selectors, two binary banks and a tied extra outside bit."""
    D, gamma = 2, F(1, 8)
    banks = list(product(range(D), repeat=2))
    arrays = list(product(banks, repeat=2))
    # Each crossing column is ordered by free bit, then by outside bit.
    def word(o, y):
        return tuple(i*j for i in y for j in o)

    def price(A):
        return tuple(v for i in range(2) for v in
                     (-A[0][i], -A[1][i], int(i == 0), int(i == 1), 0))

    def primary(e, v, extra, y):
        return word((int(e == 0), int(e == 1), *v, extra), y)

    summands = list(product(range(2), banks))
    anchors = [word((1, 1, *v, e), (1-e, 1)) for e, v in summands]
    faces = [[primary(e, v, extra, y) for extra, y in product(range(2), banks)]
             for e, v in summands]

    def point(q):
        return mix([gamma]*16, anchors+q, 10)

    checks = 0
    for A in arrays:
        opt = [max(face, key=lambda v: dot(price(A), v)) for face in faces]
        h = gamma*(sum(dot(price(A), x) for x in anchors)
                   + sum(max(dot(price(A), x) for x in face) for face in faces))
        for e, i, extra in product(range(2), repeat=3):
            j = summands.index((e, A[e]))
            opt[j] = primary(e, A[e], extra, (0, 0))
            x = point(opt)
            opt[j] = primary(e, A[e], extra, (1-i, i))
            y = point(opt)
            assert dot(price(A), x) == dot(price(A), y) == h
            for B in arrays:
                observed = dot(sub(price(B), price(A)), sub(x, y))/D
                assert observed == gamma*(B[e][i]-A[e][i])/D
                checks += 1
    print("translated average readings", checks)


if __name__ == "__main__":
    tiny = F(1, 10**30)
    assert test_rows("skew", lambda a, b: (F(1), a, b+tiny, a+1, F(0)))
    test_rows("huge", lambda a, b: (a/tiny, b*tiny, a+2*b, 4-a, 4-b, F(0)))
    test_rows("near-dependent", lambda a, b: (4+a*tiny, 4+b*tiny, F(4), F(0)))
    test_rows("quotient", lambda a, b: (F(4), a+b, 8-a-b, F(0)))
    test_rows("zero", lambda a, b: (F(0), F(0)))
    grid()
    average()
