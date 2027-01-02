"""Exact checks of the changing-pool quadratic certificates at finite sizes."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def coefficients(m):
    R, t, f = 2*m, m+1, 3*m-1
    T, U, F = Q(1, t), Q(1, 2*m), Q(R-2, f)
    K = 2*m+1
    b = (Q(3, 2)*F - Q(1, 8*f) - Q(5, 8*m))/(F-U)
    a = Q(5, 8*m)-b*U
    d = (Q(5, 8*t)-Q(3, 8*m))/(T-U)-b
    c = -Q(1, 4*m)-d*U
    eps = 2-d-2*b
    assert -c-2*a == -eps*U and a*K+Q(3, 2)*b-2 == -eps*t*(T-U)
    return a, b, c, d, eps


def pd(mat):
    """Check positive leading pivots."""
    v = [list(row) for row in mat]
    for i in range(len(v)):
        if v[i][i] <= 0:
            return False
        for j in range(i+1, len(v)):
            r = v[j][i]/v[i][i]
            for k in range(j, len(v)):
                v[j][k] -= r*v[i][k]
                v[k][j] = v[j][k]
    return True


def polarity(n, quad):
    e = [[Q(i == j) for j in range(n)] for i in range(n)]
    diag = list(map(quad, e))
    out = [[Q(0)]*n for _ in range(n)]
    for i in range(n):
        out[i][i] = diag[i]
        for j in range(i):
            s = [a+b for a, b in zip(e[i], e[j])]
            out[i][j] = out[j][i] = (quad(s)-diag[i]-diag[j])/2
    return out


def mean_check(m):
    # Check both limiting values of k at finite m. The form is affine in k.
    R, t, f = 2*m, m+1, 3*m-1
    T, U, F = Q(1, t), Q(1, 2*m), Q(R-2, f)
    K = 2*m+1
    _, _, c, d, eps = coefficients(m)
    assert 0 < eps < Q(1, m)
    patterns = ((1, 0), (2, 0), (1, 1), (0, 3))
    zff = Q(sum((R-i-j)*(R-i-j-1) for i, j in patterns), 4*f*(f-1))
    for k in [0, 3*R]:
        r = Q(k-K, m)

        def shift(h):
            return -c-d*h+r*(h-U)/8

        assert m*(shift(T)-Q(1, 2*t*(t-1))) > Q(1, 4)
        assert m*2*(shift(U)-Q(1, 4*m*(m-1))) > Q(1, 4)
        assert shift(F)-zff > Q(1, 50)

        def form(x):
            a, b, z = x
            w = 3*z/(2*f)
            # Sum of observed non-diagonal products plus the diagonal correction.
            exp = sum((i*a+j*b+(R-i-j)*w)**2 for i, j in patterns)/4
            adjusted = exp+sum(n*(shift(h)-h)*v*v for n, h, v in
                               [(t, T, a), (2*m, U, b), (f, F, w)])
            lin = (t*a+2*m*b+f*w)*(t*(T-U)*a-f*(F-U)*w)/(8*m)
            return adjusted+lin-(a*a+b*b+z*z)/100

        assert pd(polarity(3, form)), (m, k)


def center(m):
    R, t, f = 2*m, m+1, 3*m-1
    n = 3*R
    h = [Q(1, t)]*t+[Q(1, 2*m)]*(2*m)+[Q(R-2, f)]*f
    z = [[Q(0)]*n for _ in range(n)]
    for i, j in combinations(range(t+2*m), 2):
        if j < t:
            p = Q(1, 2*t*(t-1))
        elif i < t:
            p = Q(1, 8*m*t)
        else:
            p = Q(1, 4*m) if (i-t)//2 == (j-t)//2 else Q(1, 4*m*(m-1))
        z[i][j] = z[j][i] = p
    for i in range(t+2*m):
        p = ((R-1)*h[i]-sum(z[i]))/f
        for j in range(t+2*m, n):
            z[i][j] = z[j][i] = p
    p = ((R-1)*h[-1]-sum(z[-1]))/(f-1)
    for i, j in combinations(range(t+2*m, n), 2):
        z[i][j] = z[j][i] = p
    assert all(sum(row) == (R-1)*v for row, v in zip(z, h))
    a, b, c, d, _ = coefficients(m)
    x = [1]*t+[Q(1, 2)]*(2*m)+[0]*f
    for i in range(n):
        assert sum(u*v for u, v in zip(z[i], x)) == a+b*h[i]+(c+d*h[i])*x[i]
    return h, z

def inverse(mat):
    """Exact inverse of the positive definite chart form, for the rank-one tests."""
    n = len(mat)
    v = [row+[Q(i == j) for j in range(n)] for i, row in enumerate(mat)]
    for i in range(n):
        assert v[i][i] > 0
        v[i] = [t/v[i][i] for t in v[i]]
        for j in range(n):
            if i != j and v[j][i]:
                r = v[j][i]
                v[j] = [u-r*t for u, t in zip(v[j], v[i])]
    return [r[n:] for r in v]


def chart(mat, k):
    """x_last = k times the homogenizing variable minus all other variables."""
    p = len(mat)-2
    u = [Q(-1)]*p+[Q(k)]
    idx = list(range(p))+[p+1]
    return [[mat[i][j]+mat[p][j]*u[r]+mat[i][p]*u[s]+mat[p][p]*u[r]*u[s]
             for s, j in enumerate(idx)] for r, i in enumerate(idx)]


def quadratic(h, z, k, lam):
    n = len(h)
    m = n//6
    a, b, c, d, _ = coefficients(m)
    K = 2*m+1
    out = [row+[-a-b*v] for row, v in zip(z, h)]
    out.append([row[-1] for row in out]+[a*K+Q(3, 2)*b+lam])
    for i, v in enumerate(h):
        weight = Q(K-k, 8*m)*(v-Q(1, 2*m))
        out[i][i] += lam-c-d*v-weight
        out[i][-1] += weight/2
        out[-1][i] += weight/2
    return out

def guard(m, switches, mass, k):
    n = 6*m
    K = 2*m+1
    e, sigma = Q(1, 2**56), Q(1, 2**48)
    orig, table = center(m)
    pi = list(range(n))
    for i, j in switches:
        pi[i], pi[j] = pi[j], pi[i]
    h = [(1-mass)*orig[i]+mass*orig[pi[i]] for i in range(n)]
    z = [[(1-mass)*table[i][j]+mass*table[pi[i]][pi[j]] for j in range(n)] for i in range(n)]
    for i, j, sign in [(0, 1, 1), (2, 3, 1), (0, 2, -1), (1, 3, -1)]:
        z[i][j] += Q(sign, 2**65)
        z[j][i] = z[i][j]
    eps = coefficients(m)[-1]
    R = quadratic(h, z, k, e)
    inv = inverse(chart(R, k))
    v = [inv[i][-1]/inv[-1][-1] for i in range(n-1)]
    v.append(k-sum(v))
    # Check both sign guards on all real chart coordinates.
    for scale, factor in [(Q(1, 2), -eps), (Q(1), eps)]:
        adjusted = [[scale*x for x in row] for row in R]
        for i in range(n):
            w = factor*(h[i]-Q(1, 2*m))
            s = int(v[i] > Q(1, 2))
            adjusted[i][i] += w*(1-2*s)
            adjusted[i][-1] += w*s
            adjusted[-1][i] += w*s
        adjusted[-1][-1] -= factor*(m+1)*(Q(1, m+1)-Q(1, 2*m))
        assert pd(chart(adjusted, k))
    if k != K:
        assert 1/inv[-1][-1] > 2*e*(k+1)
        return 0
    # Evaluate every candidate rank-one update exactly through the inverse.
    def literal(js, value):
        d = Counter({i: 1 for i in js if i != n-1})
        d[n-1] = -value
        if n-1 in js:
            d[n-1] += k
            for i in range(n-1):
                d[i] -= 1
        return sigma*sum(a*b*inv[i][j] for i, a in d.items() for j, b in d.items()) < 1

    pins = {(i, s) for i in range(n) for s in (0, 1) if literal((i,), s)}
    edges = {(i, j) for i, j in combinations(range(n), 2) if literal((i, j), 1)}
    for trans in [list(range(n)), pi] if mass >= Q(1, 10) else [list(range(n))]:
        assert all((trans[i], 1) in pins for i in range(m+1))
        assert all((trans[i], 0) in pins for i in range(3*m+1, n))
        assert all(tuple(sorted((trans[i], trans[i+1]))) in edges
                   for i in range(m+1, 3*m+1, 2))
    if mass < Q(1, 10):
        assert (m+1, 1) not in pins
    return 2*n+comb(n, 2)


if __name__ == "__main__":
    # This stronger finite lower estimate need not hold at small m.
    try:
        mean_check(8)
    except AssertionError as exc:
        assert exc.args == ((8, 0),)
    else:
        raise AssertionError("small-size control changed")
    for m in (11, 20, 100, 1000, 10**6):
        mean_check(m)
    print("ten finite endpoint forms and one stronger small-size failure")
    swap = [(0, 12), (34, 15), (17, 19)]
    total = 0
    for k in (0, 22, 23, 24, 66):
        total += guard(11, swap, Q(1, 2), k)
    total += guard(11, swap, Q(1, 2**60), 23)
    total += guard(11, swap+[(1, 35)], Q(1, 2), 23)
    print("seven chart guards and", total, "literal tests")
