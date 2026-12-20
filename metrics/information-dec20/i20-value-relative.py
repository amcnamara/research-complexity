"""Exact controls for weakly informative pair labels, standard library only."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

linear = run_path(str(Path(__file__).with_name("i20-value-branches.py")))
dot, null = linear["dot"], linear["null"]


def matrix_vector(A, x):
    return [dot(r, x) for r in A]


def graph(q, a):
    # Each side is a copy of (x,b).
    V = list(product(range(q), repeat=a+1))
    D = q**a
    adj = [[F((dot(x[:-1], y[:-1])-x[-1]-y[-1]) % q == 0) for y in V]
           for x in V]
    assert all(sum(r) == D for r in adj)
    for i, j in product(range(len(V)), repeat=2):
        want = D if i == j else (0 if V[i][:-1] == V[j][:-1] else F(D, q))
        assert dot(adj[i], adj[j]) == want
    zeros = [F(0)]*len(V)
    print("Gram entries", q, a, len(V)**2)
    return [zeros+r for r in adj]+[r+zeros for r in zip_as_lists(adj)]


def zip_as_lists(A):
    return [list(row) for row in zip(*A)]


def clipping():
    # A small graph is enough for the exact table identities.
    graph_small = graph(2, 0)
    m = len(graph_small)+1
    w = F(1, 4000)
    d = w/10**5
    r = [1-w-d]+[w/(m-1)]*(m-1)
    B = range(m)
    Q = [[F(0)]*m for i in B]
    Q[0][0] = r[0]*(1-d)
    for i, j in product(range(1, m), repeat=2):
        Q[i][j] = (1-d)*r[i]*graph_small[i-1][j-1]
    assert all(sum(Q[i]) == r[i]*(1-d) for i in B)
    v = [[int(i == j)-r[i]/(1-d) for j in B] for i in B]
    M = [[dot(v[i], matrix_vector(Q, v[j])) for j in B] for i in B]
    assert all(sum(row) == 0 for row in M)
    T = 14*m
    grid = [1-F(T-j, 100*(T+1)) for j in range(T)]
    lev = []
    for i in B:
        g = grid[i*14:i*14+14]
        lev.extend(g[::2]+[1/z for z in g[1::2]])
    K = [[max(1-x*y, F(0)) for y in lev] for x in lev]
    a = [F(1, T)]*T
    Ka = matrix_vector(K, a)
    K0 = dot(a, Ka)
    low, high = [], []
    for i in B:
        start = i*14
        lo, hi = [null([row[j:j+7] for row in ([1]*T, lev, Ka)])
                  for j in (start, start+7)]
        for x, y in product(lo, hi):
            cross = dot(x, [dot(row[start+7:start+14], y)
                            for row in K[start:start+7]])
            if cross:
                left, right = [F(0)]*T, [F(0)]*T
                left[start:start+7] = x
                right[start+7:start+14] = [t/cross for t in y]
                low.append(left)
                high.append(right)
                break
        else:
            raise AssertionError("no pairing")
    z = [[low[i][s]+sum(M[i][j]*high[j][s] for j in B)/2
          for s in range(T)] for i in B]
    alpha = d/(10000*T*(1+max(abs(t) for row in z for t in row)))
    b = [[a[s]+alpha/d*y[s] for s in range(T)] for y in z]
    assert all(sum(row) == 1 and min(row)*T >= F(999, 1000) for row in b)
    Kb = [matrix_vector(K, row) for row in b]
    for i, j in product(B, repeat=2):
        clip = dot(b[i], Kb[j])
        assert clip == K0+alpha**2*M[i][j]/d**2
        assert 1+alpha**2*M[i][j]-d**2*clip == 1-d**2*K0
    print("Clipping identities", m*m, "dummy tags", T)


def degree():
    # Diagonal pairs are absent, neutral or randomly oriented.
    # Off-diagonal pairs are absent, neutral or point either way.
    m = 3
    count = 0
    for loops in product(range(3), repeat=m):
        for edges in product(range(4), repeat=3):
            v = [F(x > 0, m) for x in loops]
            b = [F(x == 2, 2*m) for x in loops]
            for (i, j), z in zip([(0, 1), (0, 2), (1, 2)], edges):
                v[i] += F(z > 0, m)
                v[j] += F(z > 0, m)
                b[i] += F(z == 2, m)
                b[j] += F(z == 3, m)
            t = sum(v)/m
            V, B = dot(v, v)/m, dot(b, b)/m
            assert 2*V <= t+t*t and 2*B <= t and 3*B <= 1
            assert 2*t-V-B >= 2*t/3
            count += 1
    print("Oriented kernels", count)


def constants():
    q = 10**12
    delta = F(1, 2*q)
    w, tau = delta/1000, F(1, 1000)
    gamma, d = w/1000, w/10**5
    assert delta/tau**2 < F(1, 10**5)
    assert (1-F(707, 1000))*(w+2*d) < F(294, 1000)*w
    assert (1-d)*w-4*d-F(1, 10000)*w > F(999, 1000)*w
    assert (F(2, 3)-tau)*F(999, 1000)-F(2, 1000) > F(65, 100)
    assert (1-F(65, 100)*w)*(1+2*gamma) < (1-F(32, 100)*w)**2*(1-gamma)
    print("Rational margin checks passed")


if __name__ == "__main__":
    constants()
    clipping()
    graph(2, 2)
    graph(3, 2)
    graph(5, 1)
    degree()
