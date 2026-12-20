"""Exact finite tests for the compressed cap decision. Standard library only."""
from fractions import Fraction as F
from itertools import product, combinations


def bilinear(A, x, y):
    return sum(s*t*A[i][j] for i, s in enumerate(x) for j, t in enumerate(y))


def ambient():
    letters = [(0, 0, 0)]
    for i, j in combinations(range(3), 2):
        e = tuple(int(k == i)-int(k == j) for k in range(3))
        letters.extend([e, tuple(-s for s in e)])
    A = [[2*int(i == j)-1 for j in range(3)] for i in range(3)]
    G = [[2*int(i == j)-F(2, 3) for j in range(3)] for i in range(3)]
    assert bilinear(A, [1]*3, [1]*3) == -3
    assert max(abs(v) for row in A for v in row) == 1
    assert max(abs(v) for row in G for v in row) == F(4, 3)
    for x, y in product(letters, repeat=2):
        dot = sum(s*t for s, t in zip(x, y))
        assert bilinear(A, x, y) == bilinear(G, x, y) == 2*dot
        assert bilinear(A, x, x) == 2*sum(s*s for s in x)
    print("ambient counterexample, cross scores", len(letters)**2)


def dual():
    x, y = (1, 0, -1), (0, 1, -1)
    # M = diag(1,-1), L = diag(0,1), M+L PSD.
    loss = []
    direct = []
    skew = 0
    for w in product((-1, 1), repeat=9):
        A = [w[0:3], w[3:6], w[6:9]]
        l = bilinear(A, y, y)
        loss.append(l)
        direct.append(l-bilinear(A, x, x))
        if bilinear(A, x, y) != bilinear(A, y, x):
            skew += 1
    assert max(loss) == -min(loss) == 4
    assert max(direct) == -min(direct) == 6
    assert max(loss) < 5 < max(direct)
    print("cap vertices", len(loss), "nonsymmetric compressions", skew)
    checked = 0
    for r in range(2, 7):
        for word in product(((1, 0), (-1, 0), (0, 1), (0, -1)), repeat=r):
            # t=1. Evaluate both cluster quadratic forms exactly.
            total = sum(a*a-b*b for a, b in word)
            total += F(sum(b*d for i, (_, b) in enumerate(word)
                           for j, (_, d) in enumerate(word) if i != j), r-1)
            ma, mb = (F(sum(row), r) for row in zip(*word))
            centered = sum((a-ma)**2 - F(r, r-1)*(b-mb)**2 for a, b in word)
            assert total == centered + r*ma**2
            checked += 1
    print("cluster evaluations", checked)


def binary():
    count = 0
    for d in range(2, 10):
        full = (1 << d)-1
        pairs = [(i, full ^ i) for i in range(1, full) if i < (full ^ i)]
        assert len(pairs) == (1 << (d-1))-1
        for w, sign in product(range(1 << d), [-1, 1]):
            chi = [(-1)**((w & i).bit_count()) for i in range(full+1)]
            value = sum((chi[i]+sign*chi[j])**2 for i, j in pairs)
            assert value == 2*len(pairs)*(1+sign*chi[full])
            count += 1
    print("proper binary completions", count)


if __name__ == "__main__":
    ambient()
    dual()
    binary()
