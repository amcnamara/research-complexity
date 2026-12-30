"""Check the paired averaging identities on two slots of a three-bit parity hull.

Coordinates are differences of the two assignment indicators at each position.
All sign scores in the proof use only these differences.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def slot(v, i):
    return v[3*i:3*i+3]


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b, strict=True))


low = [v for v in product((-1, 1), repeat=3) if prod(v) == -1]
high = [v for v in product((-1, 1), repeat=3) if prod(v) == 1]
points = {tuple(x*j for x, j in zip(v, mask))
          for v in high for mask in product((0, 1), repeat=3)}
P = [a + b for a in points for b in points if not any(a) or not any(b)]


def check():
    cells = ties = negative = slot_negative = 0
    for scale, reverse_order, rho in product((1, 13), (False, True), (F(9, 10), F(19, 20))):
        lam = rho**2
        K = {(x, y): (1 + lam * dot(x, y))/16 for x, y in product(low, high)}
        # Nonproduct polytope with genuine ties and opposing slot contributions.
        Q = [tuple(scale*c for c in row) for row in (
            (0, 0, 0, 0, 0, 0), (1, 2, -1, 0, 1, 0), (-1, 0, 2, 1, 0, 1),
            (0, 1, -1, -1, 1, -1), (0, 0, 0, 2, 0, 0))]
        if reverse_order:
            Q.reverse()

        def winner(w):
            return max(Q, key=lambda q: dot(w, q))

        def support(w):
            return max(dot(w, p) for p in P)

        menus = [x + y for x, y in product(low, repeat=2)]
        witnesses = {w: winner(w) for w in menus}
        W = F(sum(dot(w, witnesses[w]) for w in menus), len(menus))
        total = 0
        for i in (0, 1):
            for outside in low:
                def insert(a):
                    return a + outside if i == 0 else outside + a

                U = {x: insert(x) for x in low}
                Z = {y: insert(tuple(lam*v for v in y)) for y in high}
                # Tie resolution on U is shared by both slots.
                high_q = {y: winner(Z[y]) for y in high}
                high_r = {y: plus(high_q[y], max(P, key=lambda p: dot(Z[y], p)))
                          for y in high}
                pair = score = 0
                for x in low:
                    w = U[x]
                    q = witnesses[w]
                    assert support(w) == 2
                    ties += sum(dot(w, q) == dot(w, p) for p in Q) > 1
                    contribution = dot(x, slot(q, i))
                    slot_negative += contribution < 0
                    score += F(contribution, 4)
                    for y in high:
                        z = Z[y]
                        assert support(z) == 3*lam
                        forward = 2 + dot(w, q) - dot(w, high_r[y])
                        reverse = dot(z, high_q[y]) - dot(z, q)
                        assert min(forward, reverse) >= 0
                        cells += 1
                        negative += K[x, y] < 0
                        pair += K[x, y]*(forward+reverse)
                assert pair == 2 - 3*lam + (1-lam**2)*score
                total += pair/len(low)
        assert total == 2*(2-3*lam) + (1-lam**2)*W
    assert min(cells, ties, negative, slot_negative) > 0
    return cells, ties, negative, slot_negative


if __name__ == "__main__":
    print("paired entries, tied rows, negative weights, negative slot scores:", check())
