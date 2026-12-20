"""Exact scalar and frame tests for i20-synth-proportional."""
from fractions import Fraction as Q
from itertools import product


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def psd(A):
    """Symmetric elimination with exact Schur complements."""
    while A:
        assert all(A[i][i] >= 0 for i in range(len(A)))
        if not A[0][0]:
            assert not any(A[0])
            A = [r[1:] for r in A[1:]]
        else:
            A = [[v-r[0]*w/A[0][0] for v, w in zip(r[1:], A[0][1:], strict=True)]
                 for r in A[1:]]


def frame(k, a):
    # Three copies of a rank-k equicorrelation Gram, separate exact-zero blocks.
    colors = list(product(range(2), range(k), range(3)))
    def gram(i, j):
        return Q(i[0] == j[0])*(1 if i[1] == j[1] else a)
    b = 1+(k-1)*a
    # Colors identify the copy. Three tetrahedral sign vectors in dimension 3.
    def correction(i, j):
        return Q(i[2] == j[2])*(b*(i == j)-gram(i, j))
    def out(i, j):
        return (gram(i, j)*(1 if i[2] == j[2] else Q(-1, 3))+correction(i, j))/b
    for f in gram, correction, out:
        psd([[f(i, j) for j in colors] for i in colors])
    for i, j in product(colors, repeat=2):
        if i == j:
            assert out(i, j) == 1
        else:
            assert 3*abs(out(i, j)) <= abs(gram(i, j))
    return len(colors)**2


def clipping(n):
    # Rational circle points with parameter x, sine 2x/(1+x^2).
    a = Q(1, n)
    def point(x):
        return ((1-x*x)/(1+x*x), 2*x/(1+x*x))
    vec = [point(Q(0)), point(a/2), point(a/2)[::-1], point(a)[::-1]]
    assert all(dot(v, v) == 1 for v in vec)
    small = [(i, j) for i, j in product(range(4), repeat=2)
             if abs(dot(vec[i], vec[j])) <= 3*a/2]
    assert small == [(0, 2), (2, 0)]
    m = n//4
    old = m*m*sum((-1)**(i+j)*dot(vec[i], vec[j])
                  for i, j in product(range(4), repeat=2))
    removed = 2*m*m*dot(vec[0], vec[2])
    assert 0 <= old <= Q(1, 4)
    assert removed-old >= Q(n, 8)-1


def spectrum(t):
    # Compare the test at t^2, comparable to log(2+L).
    n = t*2**(t*t)
    for a in (Q(1, 2**(t*t//4)), 1-Q(1, t)):
        low = t*(1-a)
        high = low+n*a
        assert high+(n//t-1)*low == n
        assert high >= 2**(t*t//2)
        value = min(high, t*t)+(n//t-1)*min(low, t*t)
        assert (value*2 > n) == (a < Q(1, 2))


if __name__ == '__main__':
    count = sum(frame(k, Q(1, 2**j)) for k in range(2, 6) for j in (2, 12, 128))
    sizes = [4*m for m in range(4, 260)] + [2**256]
    for n in sizes:
        clipping(n)
    for t in range(4, 104, 2):
        spectrum(t)
    print(count, "entry tests, 36 PSD checks,", len(sizes), "clipping tests, 100 spectra")
