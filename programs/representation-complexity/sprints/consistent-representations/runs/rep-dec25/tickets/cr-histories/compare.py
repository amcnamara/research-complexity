"""Interval checks for compare.md. No optimization or floating-point arithmetic."""
from math import isqrt
import sys

from cutoff import Box, S, N, XYZ, XOR, W, dot, entropy, hb, mask, ratio
from single import A, C, D, center, sign


def inside(x, a, b):
    assert Box(a).b < x.a and x.b < Box(b).a, x


def polar(q):
    t = [p*(w-p.ln()) for p, w in zip(q, W)]
    return min(v.a for v in t[:4])+min(v.a for v in t[4:])


def sqrt(x):
    assert x.a > 0
    return Box(isqrt(x.a*S), isqrt(x.b*S)+1)


def contact(indices, price):
    p = [center[i]+Box(-10**20, 10**20) for i in indices]
    lam = Box(price)
    gap = entropy(mask(p))/2-lam*entropy(p)
    if indices == A:
        inside(gap, ".04749", ".04750")
        inside(ratio(p), ".52929", ".52930")
    else:
        inside(gap, "-.02971", "-.02970")
        inside(ratio(p), ".58101", ".58102")
    print("Duplicate, price", price, "gap", gap)

    # Symmetric positive pair. Tilt in degree at most two to ensure that
    # every opposite-parity first-order test has positive slack.
    L = [sum(sqrt(p[XOR[i][k]]/p[i]) for k in (4, 5, 6)) for i in N]
    kappa = -dot(L, sign)/sum(1/x for x in p)
    assert kappa.a > 0
    P = [y+kappa*s/x for y, s, x in zip(L, sign, p)]
    t = Box(".00001")
    u = [sqrt(x)*(-t*y/2).exp() for x, y in zip(p, P)]
    fac = [1, t, t*t, t*t*t]
    prob = [[u[i]*u[j]*fac[XYZ[XOR[i][j]].count(-1)] for j in N] for i in N]
    tot = sum(map(sum, prob))
    prob = [[x/tot for x in row] for row in prob]
    q = list(map(sum, prob))
    F = entropy(q)+dot(q, W)
    assert F.a > 0 and polar(q) > 0
    h = entropy(sum(prob, []))-entropy(q)
    assert 0 < h.a and h.b < Box(".0004").a
    I = entropy(q)-h
    # Distribution of the current XOR given two independently drawn pasts.
    cond = Box(0)
    for i in N:
        for j in N:
            law = [dot(prob[i], [prob[j][k] for k in row])/(q[i]*q[j])
                   for row in XOR]
            cond += q[i]*q[j]*entropy(law)
    gap = (entropy(mask(q))-cond)/2-lam*(I-F)
    if indices == A:
        inside(gap, ".0473", ".0474")
    else:
        inside(gap, "-.030", "-.029")
    assert (2*F-I).b < -S and I.a > Box('1.7').b
    print("Positive pair, score", F, "h", h, "gap", gap)


def same_law():
    g = list(map(Box, ["-1.653", "0", ".249", "0", "-.431", "-.271", "-.431", "-.271"]))
    assert dot(sign, g).a == dot(sign, g).b == 0
    a, b = Box(".944"), Box("1.096")
    L = [a*(1+y)+b*(x+z) for x, y, z in XYZ]
    u = [((2*x).exp()-1)/((2*x).exp()+1) for x in L]
    p = [(x+y).exp()+(x-y).exp() for x, y in zip(g, L)]
    q = [x/sum(p) for x in p]
    assert min(x.a for x in q) > Box(".049").a
    assert polar(q) > Box(".002").a
    F = entropy(q)+dot(q, W)
    inside(F, ".10475", ".10476")
    masses = mask(q)
    charges = []
    for r, row in zip(masses, XOR):
        joints = [q[i]*q[j] for i, j in enumerate(row)]
        prob = [(1+u[i]*u[j])/2 for i, j in enumerate(row)]
        charges.append(r*hb(dot(joints, prob)/r)-dot(joints, [hb(t) for t in prob]))
    first = sum(charges[1:4])/2
    full = sum(charges)/2
    second = entropy(q)-entropy(masses)/2
    inside(first, ".059472", ".059473")
    inside(full, ".108181", ".108182")
    inside(second, ".882782", ".882783")
    inside(entropy(q), "1.91591", "1.91592")
    print("Table, full and second half-charges", first, full, second)
    print("Limiting upper and lower prices", first/F, ratio(q))

    # Uniform extension to finite parameters. Each relevant entropy
    # changes by < 1e-9 and every expression below by < 1e-7.
    t = Box(".0000000000001")
    assert ((1+t)*(1+t)*(1+t)-1).b < (4*t).a
    assert ((4*t).exp()-1).b < (5*t).a
    e = 18*t
    assert (hb(e)+24*Box(2).ln()*e).b < Box(".000000001").a
    slack = Box(".0000001")
    assert (Box(".568")*F-first).a > slack.b
    assert (second-Box(".570")*F-(1-Box(".570"))*entropy(q)).b < -slack.b
    assert (full-F).a > slack.b
    assert (entropy(q)-F).a > slack.b
    assert max(w.b for w in W) < -Box("1.45").a
    assert (Box(8).ln()+sum(W)/8).b < -Box(".14").a
    assert (2*(Box(8).ln()-Box("1.45"))-Box("1.7")).b < -Box(".44").a


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    for ix, price in [(A, ".505"), (C, ".598"), (D, ".598")]:
        contact(ix, price)
    same_law()
