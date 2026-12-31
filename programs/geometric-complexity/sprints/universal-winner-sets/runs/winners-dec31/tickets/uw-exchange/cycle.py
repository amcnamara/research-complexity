"""Exact finite replay for n=k=2. The private mod-5 coordinates identify
the span of the four actual tagged vectors with the four formal generators.
All face checks compare whole sets of winning generators, ties included.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product

U = range(4)
T = range(3)
zero = (0,) * 4
e = [tuple(int(i == j) for j in U) for i in U]
bar = (-1, -1, -1, 3)
tip = (F(5, 2), F(-3, 4), F(-3, 4), 0)


def add(*args):
    return tuple(map(sum, zip(*args, strict=True)))


def neg(x):
    return tuple(-t for t in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


# Keys are labels of unit preimages in simplex lifts, even for equal outputs.
q = {(a, i, s): add(e[a], neg(e[i]), s)
     for a, i, s in product(T, T, (zero, bar))}
r = {(x, l): add(e[x], u) for x in U for l, u in q.items()}
r[None] = tip


def win(body, w):
    values = {l: dot(w, p) for l, p in body.items()}
    top = max(values.values())
    return {l for l, v in values.items() if v == top}


def test(w):
    S = {x for x in U if w[x] == max(w)}
    assert len(S) == 2
    assert win(r, w) == set(product(S, win(q, w)))
    return S


def loop():
    w0 = (0, 0, 0, -1)
    assert win(r, w0) == set(product(T, win(q, w0))) | {None}
    assert max(r[l][0] for l in win(r, w0) if l is not None) == 2 < tip[0]
    assert len(win(q, w0)) == 9
    # The common word on edge i -> i+1 is i+2, cyclically.
    dr = dq = zero
    raw = Counter()
    for i in T:
        a, b = (i + 1) % 3, (i + 2) % 3  # incoming, outgoing
        for scale in (2, 7, 10**30):
            w = add((0, 0, 0, -scale), neg(e[i]))
            assert test(w) == {a, b}
            assert win(q, w) == {(a, i, zero), (b, i, zero)}
            assert {q[l][i] for l in win(q, w)} == {-1}
            assert {r[l][i] for l in win(r, w)} == {-1}
            assert all(q[l][j] >= 0 and r[t][j] >= 0
                       for j in (a, b) for l in win(q, w) for t in win(r, w))
        # A mixed output has two legal word decompositions on every visit.
        assert r[a, (b, i, zero)] == r[b, (a, i, zero)]
        # Take independent witnesses. Use the same translated point at i=0
        # and different points at i=1,2. The label choices are all feasible.
        qa, qb = (b if i == 0 else a, i, zero), (a if i == 0 else b, i, zero)
        ra, rb = (a, qa), (b, qb)
        assert {ra, rb} <= win(r, w)
        dr = add(dr, r[rb], neg(r[ra]))
        dq = add(dq, q[qb], neg(q[qa]))
        raw[rb] += 1
        raw[ra] -= 1
    assert dr == dq != zero and len(raw) == 6 and set(raw.values()) == {-1, 1}
    print("cycle drift", dr, "corrected", add(dr, neg(dq)),
          "nonzero labelled positive rows", len(raw))


if __name__ == "__main__":
    prices = [w for w in product(range(4), repeat=4) if w.count(max(w)) == 2]
    assert len({frozenset(test(w)) for w in prices}) == 6
    print(len(prices), "eligible grid prices, all six winner sets")
    loop()
