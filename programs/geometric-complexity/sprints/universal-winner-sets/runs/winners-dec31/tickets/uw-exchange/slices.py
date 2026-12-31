"""A transverse slice matters even when both endpoint slices are points."""
from fractions import Fraction as F
from itertools import product

from cycle import add, bar, e, neg, zero
from patch import face, plus

# First four coordinates are coefficients of the tagged vectors. Coordinate
# five is along an unused ambient feature independent of their span.
U = {x + (0,) for x in e}
P = U - {e[3] + (0,)}
left, right = zero + (0,), zero + (2,)
middle = add(e[0], neg(e[1])) + (1,)
tip = (F(1, 4), F(-3, 4), F(3, 2), 0, 1)
limit = (0, 0, 0, -1, 0)


def replay(B):
    Q = plus(B, {left, bar + (0,)})
    R = plus(U, Q)
    assert face(Q, limit)[1] == B and face(R, limit)[1] == plus(P, B)
    assert {b for b in B if b[-1] != 1} == {left, right}
    return Q, R


def transverse():
    base_q, base_r = replay({left, right})
    q, r = replay({left, middle, right})
    enlarged = r | {tip}
    assert max(x[2] for x in r) == 1 < tip[2]
    assert face(enlarged, limit)[1] == plus(P, face(q, limit)[1]) | {tip}
    visits = 0
    for s in product(range(4), repeat=4):
        if s.count(max(s)) != 2:
            continue
        for t in (-9, -3, -1, 0, 1, 3, 9):
            w = s + (t,)
            assert face(enlarged, w)[1] == plus(face(U, w)[1], face(q, w)[1])
            visits += 1
    # Applying the same change at the rigid comparison fails already here.
    w = (0, -1, 0, -2, 0)
    assert face(base_r | {tip}, w)[1] == {tip}
    assert face(base_r, w)[1] == plus(face(U, w)[1], face(base_q, w)[1])
    print(visits, "eligible tests, equal endpoint slices, rigid comparison rejects tip")


def neither_inclusion():
    # Independent test back in four coordinates, without the transverse axis.
    b0 = (1, F(-1, 2), F(-1, 2), 0)
    b1 = (0, -1, 1, 0)
    b2 = neg(b1)
    q = plus({b0, b1, b2}, {zero, bar})
    r = plus(set(e), q)
    dropped = add(e[0], b0)
    added = (2, F(-3, 4), F(-1, 4), 0)
    changed = (r - {dropped}) | {added}
    tests = 0
    for w in product(range(5), repeat=4):
        if w.count(max(w)) != 2:
            continue
        assert face(changed, w)[1] == plus(face(set(e), w)[1], face(q, w)[1])
        tests += 1
    p = (0, 0, 0, -1)
    for sign, body, point in [(1, r, dropped), (-1, changed, added)]:
        winners = face(body, p)[1]
        assert face(winners, e[0]) == (2, {point})
        # Opposite signs of the support difference after a common addition.
        w = (8, sign, 0, 0)
        pad = plus(set(e[:3]), {neg(v) for v in e[:3]})
        before = face(plus(face(r, p)[1], pad), w)[0]
        after = face(plus(face(changed, p)[1], pad), w)[0]
        assert before - after == F(sign, 4)
    print(tests, "eligible tests, both limit inclusions fail, gaps +1/4 and -1/4")


if __name__ == "__main__":
    transverse()
    neither_inclusion()
