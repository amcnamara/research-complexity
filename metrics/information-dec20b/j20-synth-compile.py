"""Small controls for (3)-(8), not a production TT compiler. Standard Python."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, lcm, prod, sqrt


def root(x, b=48):
    """Dyadic floor of sqrt of an exact nonnegative rational."""
    return F(isqrt((x.numerator << (2*b)) // x.denominator), 1 << b)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y, strict=True)), F(0))


def gram(rows):
    return [[dot(x, y) for y in rows] for x in rows]


def mm(A, B):
    return [[dot(x, y) for y in zip(*B)] for x in A]


def tr(A):
    return list(zip(*A))


@lru_cache(None)
def fit(k, m):
    # Exact LS via normal equations on [0,1].
    grid = [F(i, m-1) for i in range(m)]
    powers = [sum(x**j for x in grid) for j in range(2*k+1)]
    a = [powers[i:i+k+1] + [F(i == j) for j in range(k+1)] for i in range(k+1)]
    for j in range(k+1):
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(k+1):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    inv = [row[k+1:] for row in a]
    return grid, inv


@lru_cache(None)
def weights(k, m, t):
    grid, inv = fit(k, m)
    c = mm([[t**i for i in range(k+1)]], inv)[0]
    vals = [dot(c, [x**i for i in range(k+1)]) for x in grid]
    assert sum(map(abs, vals))**2 <= 4*m
    for i in range(k+1):
        assert dot(vals, [x**i for x in grid]) == t**i
    return vals


def grid_checks():
    for k in [1, 2, 4, 6]:
        m = 8*(k+1)**3+1
        for t in [F(0), F(1), F(3, 17), F(1, 2**90)]:
            weights(k, m, t)
    # Unstable alternative: square interpolation on a uniform grid.
    k, t = 32, F(1, 64)
    nodes = [F(i, k) for i in range(k+1)]
    loss = sum(abs(prod((t-y)/(x-y) for y in nodes if y != x)) for x in nodes)
    assert loss > 10**6
    print("16 exact LS rows, degree-32 equally spaced interpolation amplification >", int(loss))


def jacobi(J, tau):
    n = len(J)
    I = [[F(i == j) for j in range(n)] for i in range(n)]
    U, A = I, J
    steps = 0
    while True:
        off = [(i, j) for i in range(n) for j in range(i)]
        err = 2*sum(A[i][j]**2 for i, j in off)
        if err <= tau**2:
            assert mm(tr(U), U) == I
            assert mm(mm(tr(U), J), U) == A
            return U, [A[i][i] for i in range(n)], steps
        i, j = max(off, key=lambda pair: abs(A[pair[0]][pair[1]]))
        b = A[i][j]
        lo, hi = F(0), F(1)
        while True:
            t = (lo+hi)/2
            c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            z = (c*c-s*s)*b + (A[j][j]-A[i][i])*c*s
            if abs(2*z) <= abs(b):
                break
            if b*z > 0:
                lo = t
            else:
                hi = t
        Q = [row[:] for row in I]
        Q[i][i] = Q[j][j] = c
        Q[i][j], Q[j][i] = -s, s
        U, A = mm(U, Q), mm(mm(tr(Q), A), Q)
        assert A[i][j] == z
        assert 2*sum(A[x][y]**2 for x, y in off) == err-2*(b*b-z*z)
        steps += 1


def unit(y):
    sign = -1 if y[0] < 0 else 1
    radius = root(dot(y, y), 72)
    v = [F((x*2**48)//(radius+abs(y[0])), 2**48) for x in y[1:]]
    u = dot(v, v)
    f = [sign*(1-u)/(1+u)] + [2*x/(1+u) for x in v]
    assert dot(f, f) == 1
    return f


def small_train():
    # Two hidden states, binary letters. Reduced grid for full small expansion.
    k, m = 2, 7
    levels = 2*k
    grid, _ = fit(k, m)
    nodes = [(j, F(0)) for j in range(2)]
    for j, ell in product(range(2), range(levels)):
        nodes += [(j, (1+x)/2**(ell+1)) for x in grid]

    def posterior(j, t):
        p = [1/(1+t), t/(1+t)]
        return p if j == 0 else p[::-1]

    small = F(1, 2**180)
    # T[x][i][h]. Include a zero letter from one state.
    T = [[[F(1, 2)-small, small], [F(2, 7), F(5, 7)]],
         [[F(0), F(1, 2)], [F(0), F(0)]]]
    start = [F(3, 7), F(4, 7)]

    def synth(a, end):
        rows = []
        for A in T:
            b = mm([a], A)[0]
            mass = sum(b)
            if end:
                rows.append([root(mass)])
                continue
            row = [F(0)]*len(nodes)
            if mass:
                j = int(b[1] > b[0])
                t = b[1-j]/b[j]
                if t <= F(1, 2**levels):
                    row[j] = root(mass/(1+t))
                else:
                    ell = next(l for l in range(levels) if t*2**(l+1) > 1)
                    for i, lam in enumerate(weights(k, m, t*2**(ell+1)-1)):
                        z = 2+(j*levels+ell)*m+i
                        v = nodes[z][1]
                        row[z] = (1 if lam >= 0 else -1)*root(mass*lam**2*(1+v)/(1+t))
            rows.append(row)
        return rows

    Z = [[synth(start, False)]] + [
        [synth(posterior(*node), end) for node in nodes] for end in [False, True]]
    # Reconstruct all words only as a cross-check of the right contraction.
    R, Q = [[[F(1)]]], [[F(1)]]
    for layer in reversed(Z):
        blocks = [mm(rows, Q) for rows in layer]
        Q = [sum(pair, []) for pair in blocks]
        S = [[F(0)]*len(layer) for _ in layer]
        for x in range(2):
            A = [rows[x] for rows in layer]
            H = mm(mm(A, R[0]), tr(A))
            S = [[u+v for u, v in zip(s, h)] for s, h in zip(S, H)]
        assert S == gram(Q)
        R.insert(0, S)
    law = []
    for word in product(range(2), repeat=3):
        a = start
        for x in word:
            a = mm([a], T[x])[0]
        law.append(sum(a))
    assert sum(law) == 1 and min(law) == 0
    err = sum((float(x)-sqrt(float(p)))**2 for x, p in zip(Q[0], law))
    assert err < 0.02
    # Intentionally truncate to one to exercise two successive losses.
    C, left, loss, steps = [[F(1)]], [F(1)], F(0), 0
    for i, layer in enumerate(Z):
        E = [mm(C, [rows[x] for rows in layer])[0] for x in range(2)]
        if i == 2:
            break
        J = mm(mm(E, R[i+1]), tr(E))
        U, diag, n = jacobi(J, F(1, 2**18))
        steps += n
        u = tr(U)[int(diag[1] > diag[0])]
        left = [v*w for v in left for w in u]
        C = mm([u], E)
        loss += min(diag)
    y = tr(E)[0]
    w = [u*v for u in left for v in y]
    assert dot(Q[0], Q[0])-dot(w, w) == loss
    assert sum((x-z)**2 for x, z in zip(Q[0], w)) == loss
    f = [u*v for u in left for v in unit(y)]
    assert dot(f, f) == 1
    assert steps > 0
    print("58 synthetic nodes, 8 words, exact Gram and two nested losses, rotations", steps,
          "root error", sqrt(err))


def offset():
    for b in (1, 12, 120):
        for i in range(-24, 25):
            f = unit([F(i), F(-1), F(1, 2**b)])
            h = lcm(*(a.denominator for a in f))
            c = F(1, 2*h*2**b)
            g = [a+c for a in f]
            assert min(map(abs, g)) >= c
            assert sum(a*a/dot(g, g) for a in g) == 1
    assert jacobi([[F(1), F(0)], [F(0), F(1)]], F(1, 2**100))[2] == 0
    print("147 offset tests, exact tie, normalization passed")


if __name__ == "__main__":
    grid_checks()
    small_train()
    offset()
