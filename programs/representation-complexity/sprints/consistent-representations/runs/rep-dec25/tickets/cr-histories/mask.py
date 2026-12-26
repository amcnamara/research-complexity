"""Dimension-free arithmetic for mask.md. No large probability arrays."""
from cutoff import Box, S, W, dot, entropy, hb, mask
from single import A, center, sign
import sys


def bounds(n, bias):
    p = 3*(-n*bias*bias/2).exp()
    assert 2*p.b < S
    h = hb(p)+p*Box(7).ln()
    loss = 3*n*bias*bias*bias*bias
    print(n, "reports, posterior entropy bound", h, "mask bound", loss)
    return h, loss


def two_marginals():
    # Use strictly outward versions of the numbers in compare.py.
    b = 1/Box(400)
    h, loss = bounds(4480000, b)
    assert h.b < Box(".00004").a and loss.b <= Box(".000526").a
    weak = Box(".568")*(Box(".10475")-3*b*b)-Box(".059473")
    assert weak.a > 0
    strong = (Box(".570")*Box(".10475")+(1-Box(".570"))*(Box("1.91591")-h)
              -Box(".882783")-loss/2)
    assert strong.a > 0
    assert (2*(Box(8).ln()-Box("1.45"))-Box("1.91591")+h).b < 0


def all_credit():
    b = Box(".01")
    h, loss = bounds(200000, b)
    assert h.b < Box(".0017").a and loss.b <= Box(".006").a
    loss += 256*b*b*b*b
    assert loss.b < Box(".00601").a

    # Triple q=a-e*s with s^T log q matching log cosh of the field.
    def cosh(x):
        return (x.exp()+(-x).exp())/2
    contrast = (cosh(4*b)/cosh(2*b)/cosh(2*b)/cosh(2*b)/cosh(2*b)).ln()
    assert -Box(".0000002").a < contrast.a < contrast.b < 0
    err = Box(".000000004")
    assert (-64*err).b < contrast.a and dot(sign, W).b < -5*S
    a = [center[i]+Box(-10**20, 10**20) for i in A]
    q = [v-Box(0, err.b)*s for v, s in zip(a, sign)]
    assert entropy(q).a > Box("1.91").b
    lam = Box(".505")
    delta = entropy(mask(q))/2+lam*dot(q, W)
    assert delta.a > Box(".04748").b
    assert (delta-(1-lam)*h-loss/2).a > Box(".043").b
    assert max(w.b for w in W) < -Box("1.45").b
    span = Box(max(w.b for w in W)-min(w.a for w in W),
               max(w.b for w in W)-min(w.a for w in W))
    assert span.b < Box("2.1").a
    assert (Box(8).ln()+sum(W)/8+span*3*b/2).b < -Box(".10").b
    print("Deficit lower bound including all mask credit:", delta-(1-lam)*h-loss/2)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    two_marginals()
    all_credit()
