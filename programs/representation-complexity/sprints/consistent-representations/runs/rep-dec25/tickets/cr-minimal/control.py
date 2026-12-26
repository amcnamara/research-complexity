"""Outward intervals for the actual two-block test. Python 3.12+."""
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cr-rate"))
from single import Box, S, certificate, sign, target

B = range(4)
R = range(16)
XYZ = sorted(product([1, -1], repeat=3), key=lambda x: -x[0]*x[1]*x[2])
X = [(t, *(t*a for a in y)) for t in [1, -1] for y in XYZ]
W, _ = certificate()
LN2 = Box(2).ln()
V = [w-LN2 for w in W]*2


def H(q):
    return -sum(x*x.ln() for x in q if x.b)


def check(x, lo, hi):
    assert Box(lo).b < x.a <= x.b < Box(hi).a, x


# All coefficients in hundredths. C is counted in both directions,
# including twice on its diagonal. Fields and local pairs are shared.
A = [-33, -36, -196, -42, -19, -36]
C = [-93, -113, -115, -180, 9, 15, -111, 8, -114, -91]
D = [-260, -88, -94, -259]


def logweight(x, y):
    return (sum(v*(x[i]+y[i]) for i, v in enumerate(D))
            + sum(v*(x[i]*x[j]+y[i]*y[j])
                  for v, (i, j) in zip(A, combinations(B, 2)))
            + sum(v*(x[i]*y[j]+x[j]*y[i])
                  for v, (i, j) in zip(C, combinations_with_replacement(B, 2))))


def original():
    lw = [[logweight(x, y) for y in X] for x in X]
    top = max(map(max, lw))
    mass = [[((Box(k)-top)/100).exp() for k in row] for row in lw]
    z = sum(map(sum, mass))
    p = [[k/z for k in row] for row in mass]
    assert min(k.a for row in p for k in row) > 0
    assert all(lw[i][j] == lw[j][i] for i, j in product(R, repeat=2))
    return p


def score(q):
    return H(q)+sum(q[i]*V[i] for i in R)


def verify():
    g = -sum(s*w for s, w in zip(sign, W))
    cap = sum(w.exp() for w in W).ln()
    check(g, "5.3008", "5.301")
    check(cap, ".16864", ".16865")
    check(H(target)+sum(v*w for v, w in zip(target, W)), ".02145", ".02146")
    p = original()
    m = list(map(sum, p))
    f = score(m)
    tc = 2*H(m)-H([v for row in p for v in row])
    total = 2*f-tc
    print("Singleton, mutual information, total", f, tc, total)
    check(f, ".038", ".039")
    check(total, "-1.072", "-1.070")
    trial, avg, cells = [], [], []
    for i, j in product(B, repeat=2):
        mean = Box(0)
        for a, b in product([1, -1], repeat=2):
            u = [sum((p[k][l] for l in R if X[l][j] == b), Box(0))
                 if X[k][i] == a else Box(0) for k in R]
            z = sum(u)
            assert z.a > 0
            val = score([v/z for v in u])+LN2
            mean += z*val
            if a == 1 and b == -1:
                trial.append(val)
                cells.append(z)
        avg.append(mean)
    for ident, values in [("First (+,-)", trial), ("Cell mass", cells),
                          ("First averaged over pins", avg)]:
        print(ident, Box(min(v.a for v in values), max(v.b for v in values)))
    assert all(v.a > Box(".039").b for v in trial)
    assert all(v.b < Box("-.052").a for v in avg)
    assert all(v.a > Box(".229").b for v in cells)


if __name__ == "__main__":
    verify()
