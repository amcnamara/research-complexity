"""Exact n=k=2 replay of the single-face replacement, including a tied join."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from cycle import e, tip, dot, add, neg, zero, T


def plus(X, Y):
    return {add(x, y) for x in X for y in Y}


def scale(a, x):
    return tuple(a * b for b in x)


def face(X, w):
    values = {x: dot(w, x) for x in X}
    h = max(values.values())
    return h, {x for x in values if values[x] == h}


P = {e[i] for i in T}
Q = plus(P, {neg(u) for u in P})
R = plus(set(e), Q)
w0 = (0, 0, 0, -1)
A = face(R, w0)[1]
assert A == plus(P, Q)
K = A | {tip}
anchor = (F(1, 3), F(1, 3), F(1, 3), 0)
cut = {r for r in R if dot(w0, r) <= -1}
assert cut == R - A
# The point one quarter of the way from the anchor to the tip is in P.
assert add(anchor, scale(F(1, 4), add(tip, neg(anchor)))) == (F(7, 8), F(1, 16), F(1, 16), 0)
V = {scale(4, add(r, neg(anchor))) for r in cut}
H = V | {zero}
Q1 = plus(Q, H)
R1 = K | plus(R, V)
assert face(Q1, w0)[1] == Q
assert face(R1, w0)[1] == K
assert max(x[0] for x in plus(P, Q)) == 2 < tip[0]


def check(w):
    _, Uwin = face(set(e), w)
    assert len(Uwin) == 2
    g, win = face(R, w)
    v, _ = face(V, w)
    t, alt = face(K, w)
    if win <= A:
        assert alt == win and t == g
    else:
        assert v == 4 * (g - dot(w, anchor)) > 0 and t < g + v
    # Whole maximizing generator sets, including both sources in a tie.
    score, new = face(R1, w)
    assert score == g + max(v, 0)
    assert new == plus(Uwin, face(Q1, w)[1])
    assert new == plus(win, face(H, w)[1])
    return ('inside' if win <= A else 'outside', (v > 0) - (v < 0))


if __name__ == "__main__":
    counts = Counter(check(w) for w in product(range(5), repeat=4) if w.count(max(w)) == 2)
    assert set(counts) == {('inside', -1), ('inside', 0), ('inside', 1), ('outside', 1)}
    print(sum(counts.values()), "eligible price tests", sorted(counts.items()))
