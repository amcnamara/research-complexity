"""Hour-six checks using exact finite channels and small conditional laws."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random


def test_conditional(m, weights):
    # The supplier reports its row modulo m. Use P and its adjoint directly.
    rows = len(weights)
    cols = len(weights[0])
    wx = [sum(row) for row in weights]
    wy = [sum(col) for col in zip(*weights)]
    total = sum(wx)
    assert min(wx + wy) > 0
    p = [[F(sum(weights[x][y] for x in range(a, rows, m)), wy[y])
          for a in range(m)] for y in range(cols)]
    t = [[sum(F(weights[x][y], wx[x]) * p[y][a] for y in range(cols))
          for a in range(m)] for x in range(rows)]
    q = [[sum(F(weights[x][y], wy[y]) * t[x][a] for x in range(rows))
          for a in range(m)] for y in range(cols)]
    score = a_mean = v = 0
    for y in range(cols):
        z = [p[y][a] - F(4, 3) * q[y][a] for a in range(m)]
        assert sum(z) == F(-1, 3)
        positive = [s for s in z if s > 0]
        a = F(len(positive), m)
        score += F(wy[y], total) * sum(positive)
        a_mean += F(wy[y], total) * a
        v += F(wy[y], total) * a * (1-a)
    assert (3*score+a_mean)**2 <= (m-1)*v
    assert (6*score+1)**2 <= m
    if m == 5:
        assert v <= F(2, 5)*a_mean + F(2, 25) and score <= F(1, 5)
    if m == 6:
        assert (9*score+1)**2 <= 10
    return score


def test_laws():
    rng = Random(170627)
    count = 0
    for m in range(1, 13):
        for _ in range(64):
            law = [[rng.randrange(6) + int(x % 4 == y) + int(x == 0)
                    for y in range(4)] for x in range(m+3)]
            test_conditional(m, law)
            count += 1
    print(count, "conditional laws with 1 to 12 labels")


def erasure(m, k, p):
    # Integrate over the hidden set and every ordered visible mismatch.
    hit, step = [[F(0)]*m for _ in range(2)]
    for s in combinations(range(m), k):
        law = [p/k if i in s else (1-p)/(m-k) for i in range(m)]
        assert sum(law) == 1
        for i in range(m):
            for j in range(m):
                step[(i-j) % m] += law[i]*law[j] / comb(m, k)
                if j in s:
                    hit[(j-i) % m] += law[i] / comb(m, k)
    a = F(k, m)
    beta = (p-a)**2 / ((m-1)*a*(1-a))
    assert 0 < beta < 1 and hit[0] == p and sum(hit) == k
    assert step == [beta*(i == 0)+(1-beta)/m for i in range(m)]
    dist = [F(1)]+[F(0)]*(m-1)
    actual = []
    for d in range(65):
        actual.append(sum(x*y for x, y in zip(dist, hit)))
        assert actual[-1] == a+(p-a)*beta**d
        dist = [sum(dist[j]*step[(i-j) % m] for j in range(m)) for i in range(m)]
    return actual


def channels():
    x = erasure(5, 1, F(74, 125))
    y = erasure(7, 2, F(837, 1000))
    assert x[0] < F(2, 3) and y[1] > F(1, 3)
    mixed = [(139*p+61*q)/200 for p, q in zip(x, y)]
    assert mixed[0] == F(26669, 40000)
    assert mixed[0] * F(65535, 65536) > F(2, 3)
    assert max(mixed[1:]) == F(3999458970217, 12000000000000) < F(1, 3)
    assert (139*5+61*7) == 1122
    print("Mixture", mixed[0], max(mixed[1:]), "through 64 mismatches")


def grid():
    # Numerical check of the author's rate equation, separate from the proof.
    with localcontext() as ctx:
        ctx.prec = 40
        lo, hi = D(1), D(8)
        for _ in range(100):
            a = (lo + hi)/2
            u = (1 + 1/(2*a))/2
            f = a*(u*(4*u/3).ln() + (1-u)*(4*(1-u)).ln())/D(3).ln()
            if f > D("0.5"):
                hi = a
            else:
                lo = a
        assert D("2.7860470") < lo/2 < hi/2 < D("2.7860471")
        print("Square constrained leading coefficient", lo/2)


if __name__ == "__main__":
    test_laws()
    channels()
    grid()
