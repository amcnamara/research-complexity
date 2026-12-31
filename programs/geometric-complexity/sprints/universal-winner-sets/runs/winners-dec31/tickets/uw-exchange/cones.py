"""Closed-cone test, n=k=2. The three chosen positive faces are two
triangles over the same triple and one over a different triple.
"""
from fractions import Fraction as F
from itertools import product

from cycle import e, add, neg, zero, dot
from patch import face, plus, scale


U = {x + (0,) for x in e}
R = plus(U, {zero + (z,) for z in (0, 1)})
targets = [(3, 1), (3, -1), (2, 1)]  # omitted word, transverse price


def price(i, t):
    return neg(e[i]) + (t,)


def summands(i, t):
    p = price(i, t)
    h, A = face(R, p)
    assert len(A) == 3
    r = scale(F(1, 3), add(*A))
    cut = {x for x in R if dot(x, p) <= h - 1}
    assert cut == R - A
    V = {scale(4, add(x, neg(r))) for x in cut}
    a, b, c = [e[j] + (0,) for j in range(4) if j != i]
    axis = add(a, scale(F(-1, 2), add(b, c)))
    lateral = add(b, neg(c))
    pair, tests = {}, {}
    for s in (1, -1):
        apex = scale(F(1, 4), add(axis, scale(s, lateral)))
        small = {apex, lateral, neg(lateral)}
        for x in small:
            z = add(r, scale(F(1, 4), x))
            assert min(z) >= 0 and sum(z[:4]) == 1 and z[i] == 0 and z[-1] == r[-1]
        pair[s] = V | small
        assert face(pair[s], p) == (0, small)
        tests[s] = add(a, scale(F(s, 16), lateral))
    return p, A, pair, tests


if __name__ == "__main__":
    data = [summands(*item) for item in targets]
    eligible = closed = 0
    for w in product(range(3), repeat=4):
        for t in (-3, -1, 0, 1, 3):
            u = w + (t,)
            nwin = w.count(max(w))
            faces = [{s: face(pair[s], u) for s in (1, -1)} for _, _, pair, _ in data]
            if nwin == 2:
                assert all(f[1] == f[-1] for f in faces)
                eligible += 1
            win = face(R, u)[1]
            for p, A, _, tests in data:
                if A <= win:  # closed normal cone, including its boundary
                    assert nwin >= 3
                    assert all(f[1][0] == f[-1][0] for f in faces)
                    for sign, v in tests.items():
                        # Lexicographic second exposure at p then v. The
                        # original positive body equals U+Q and cancels.
                        score = add(scale(100, p), v)
                        gap = sum(face(f[1][1], score)[0] - face(f[-1][1], score)[0]
                                  for f in faces)
                        assert gap == F(sign, 16)
                    closed += 1
    print(eligible, "eligible scores and", closed, "closed-cone incidences with both gaps")
