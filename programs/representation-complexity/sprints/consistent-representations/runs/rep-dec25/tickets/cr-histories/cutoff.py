"""Rigorous constants for cutoff.md. Run with the sibling cr-rate present."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cr-rate"))
from single import Box, S, certificate, dot

N = range(8)
XYZ = sorted(product([1, -1], repeat=3), key=lambda x: -x[0]*x[1]*x[2])
XOR = [[XYZ.index(tuple(a*b for a, b in zip(x, y))) for y in XYZ] for x in XYZ]
CHAR = [[Box(x[0]**i * x[1]**j * x[2]**k) for x in XYZ]
        for i, j, k in product(range(2), repeat=3) if i+j+k]
W, _ = certificate()
FACE = (0, 4, 5, 6, 7)


def entropy(prob):
    return -sum(t*t.ln() for t in prob if t.b != 0)


def hb(x):
    return entropy([x, 1-x])


def mask(q):
    return [dot(q, [q[i] for i in row]) for row in XOR]


def ratio(v):
    return entropy(mask(v))/(-2*dot(v, W))


def center():
    a, b = Box(".315007822063393"), Box(".147380003699342")
    c = (1-a-2*b)/2
    return [a, Box(0), Box(0), Box(0), b, c, b, c]


def tangent(v, lam):
    cost = [-x.ln() for x in mask(v)]
    modes = [dot(cost, row) for row in CHAR]
    gradient = [dot([cost[i] for i in row], v)+lam*w for row, w in zip(XOR, W)]
    return modes, gradient


def verify():
    v = center()
    assert sum(v).a == S == sum(v).b
    lam = ratio(v)
    assert lam.a > Box(".672318430").b
    assert lam.b < Box(".672318431").a
    assert min(-w.b for w in W) > S
    eig, g = tangent(v, lam)
    assert max(t.b for t in eig) < -Box(".12").b
    assert max(x.b for x in g) - min(g[i].a for i in FACE) < Box(".000000001").a
    assert max(g[i].b for i in (1, 2, 3)) < min(g[i].a for i in FACE)-Box(".8").b
    # A maximizer lies in this box by applying the tangent at v.
    r = Box(".0002")
    assert (Box(".12")*r*r).a > 2*Box(".000000001").b
    u = [x+Box(-r.b, r.b) for x in v]
    # The ratio at any maximizer is at most lam+10^-9.
    eig1, g1 = tangent(u, lam+Box(0, 10**23))
    assert max(t.b for t in eig1) < -Box(".08").b
    assert max(g1[i].b for i in (1, 2, 3)) < min(g1[i].a for i in FACE)
    face_score = sum(u[i]*(W[i]-u[i].ln()) for i in FACE)
    assert face_score.a > Box(".04").b
    assert (entropy(v)+dot(v, W)).a > Box(".048").b
    assert (entropy(v)+dot(v, W)).b < Box(".049").a
    print("Ratio at the rational center:", lam)
    print("All maximizers lie on the five-point face, max nonconstant eigenvalue < -.08.")

    # Concavity along the diagonal reduces the entropy test to one endpoint.
    a = Box(".14924")
    assert hb(a).a > Box(".42138").b
    assert (hb(2*a*(1-a))-2*Box(".672318432")*hb(a)).a > 0
    print("Endpoint entropy:", hb(a))


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    verify()
