"""Interval controls for the distinguished-spin payment and triangle.
Uses only the standard library and the sibling cr-rate certificate.
"""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cr-rate"))
from single import Box, certificate, sign

W, _ = certificate()
LN2 = Box(2).ln()
xyz = sorted(product([1, -1], repeat=3), key=lambda x: -x[0]*x[1]*x[2])


def entropy(q):
    return -sum(t*t.ln() for t in q if t.b)


def normalize(v):
    z = sum(v)
    return [t/z for t in v]


def stronger():
    r = [208, 55, 83, 55, 114, 150, 114, 221]
    assert sum(r) == 1000
    m = [429+144*(x+z)+89*y for x, y, z in xyz]
    h = [Box(v)/1000 for v in m]
    p = [1/(1+(-2*t).exp()) for t in h]
    plus = [k*v/1000 for k, v in zip(r, p)]
    minus = [k*(1-v)/1000 for k, v in zip(r, p)]
    deficit = LN2-entropy([sum(plus), sum(minus)])
    score = entropy(plus+minus)-LN2
    for i, u in enumerate(xyz):
        j = xyz.index(tuple(-x for x in u))
        score += W[i]*plus[i]+W[j]*minus[i]
    print("Score, deficit and excess at 2/3", score, deficit, score+2*deficit/3)
    assert (score+2*deficit/3).a > Box(".001").b
    assert (score+deficit/2).b < 0
    # Cubic coefficient needed when representing this law as a marginal.
    g = [(Box(v)/1000).ln()-(t.exp()+(-t).exp()).ln() for v, t in zip(r, h)]
    cubic = sum(v*t for v, t in zip(sign, g))/8
    print("Cubic", cubic)
    assert cubic.b < 0


def triangle():
    # The auxiliary visible spin has field and three couplings all ln 2.
    # Remove the degree at most two terms of its log partition function.
    def log_cosh(t):
        return ((t.exp()+(-t).exp())/2).ln()

    k = (log_cosh(4*LN2)-4*log_cosh(2*LN2))/8
    assert k.b < 0 and max(w.b for w in W) < Box("-1.45").a
    # Summing over the auxiliary and free signs leaves the following exact
    # weight on the three designated spins and their noisy internal copies.
    def pairs(x):
        a, b, c = x
        return a*b+b*c+c*a

    mass = []
    mismatch = [Box(0)]*3
    for t in xyz:
        row = Box(0)
        for i, u in enumerate(xyz):
            w = (sign[i]*k + Box(pairs(t)-pairs(u))/10
                 + 6*(sum(a*b for a, b in zip(t, u))-3)).exp()
            row += w
            for j in range(3):
                if t[j] != u[j]:
                    mismatch[j] += w
        mass.append(row)
    r = normalize(mass)
    d = 3*LN2-entropy(r)
    spent = Box(0)
    for i in range(3):
        pair = [sum(p for p, t in zip(r, xyz) if t[:i]+t[i+1:] == b)
                for b in product([1, -1], repeat=2)]
        spent += LN2-entropy(r)+entropy(pair)
        delta = mismatch[i]/sum(mass)
        high = max(w.b for w in W)
        cap = 2*LN2+entropy([delta,1-delta])+Box(high, high)
        assert cap.b < Box("-.06").a
    print("Triangle k, total deficit, excess over twice the deficit", k, d, spent-2*d)
    assert (spent-2*d).a > Box(".0067").b


if __name__ == "__main__":
    stronger()
    triangle()
