"""Exact-mass controls for a fixed shared seed, label history, and boundary types."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import fsum, log2

bits = (0, 1)


def project(rows, keys):
    law = defaultdict(F)
    for item, p in rows:
        law[tuple(item[c] for c in keys)] += p
    return law


def entropy(rows, keys):
    return -fsum(float(p)*log2(p) for p in project(rows, keys).values() if p)


def info(rows, x, y, z):
    return (entropy(rows, x+z)+entropy(rows, y+z)
            -entropy(rows, z)-entropy(rows, x+y+z))


def freeze(private):
    # H1=A, H2=(A,B), third speaker chosen by A. All symbols fair.
    # Each triangular label assignment is chosen by the earlier symbols.
    rows = []
    for a, b, c, noise in product(bits, repeat=4):
        z = a ^ b ^ c ^ noise
        rows.append((dict(i=a, j=a^b, k=a^c, z=z), (private if noise else 1-private)/8))
    for pair in combinations("ijk", 2):
        law = project(rows, "".join(pair)+"z")
        assert len(law) == 8 and all(p == F(1, 8) for p in law.values())
    joint = project(rows, "ijkz")
    tv = sum(abs(p-F(1, 16)) for p in joint.values())/2
    assert tv == F(1, 2)-private
    for address in product(bits, repeat=3):
        assert abs(8*joint[address+(0,)]-F(1, 2)) == tv
    return tv


def exchange(beta, sender):
    # Independent replacement bits A and B, then masked forward and reverse
    # messages. A fresh activation bit belongs to Alice's private tape.
    rows = []
    for x, s, a, b, active in product(bits, repeat=5):
        item = dict(x=x, s=s, a=a*active, b=b*active, c=active,
                    f=active*(x^a^b), r=active*(s^a^b), u=a, v=b)
        p = (beta if active else 1-beta)/16
        rows.append((item, p))
    own, incoming, main = ("sv", "a", "f") if sender == "x" else ("xuc", "b", "r")
    assert abs(info(rows, sender, "c"+incoming, own)) < 1e-12
    assert abs(info(rows, sender, main, own+"c")) < 1e-12
    assert abs(info(rows, sender, "cabfr", own)-float(beta)) < 1e-12


def correction(bits):
    tau = F(1, 2**bits)
    e = tau**3
    # On a request, low leaf has chance tau. Off request it is certain.
    # At each leaf X is already known and each requested target is a fair
    # pair on its own two symbols. Third symbol forbidden for that row.
    assert tau/(1+tau) < tau
    target = (F(1, 2), F(1, 2), F(0))
    high = (target[0]-e, target[1], e)
    retained = [x if x >= tau else F(0) for x in high]
    private = [x/sum(retained) for x in retained]
    fixed = [tau*x+(1-tau)*y for x, y in zip(target, private)]
    theta = 2*max(abs(x-y) for x, y in zip(target, fixed))
    residual = [(x-(1-theta)*y)/theta for x, y in zip(target, fixed)]
    assert min(residual) >= 0 and sum(residual) == 1 and residual[2] == 0
    assert all((1-theta)*y+theta*z == x for x, y, z in zip(target, fixed, residual))


def boundary(n):
    # One rare cell in n copies of a two-cell law. Exact lower bound from
    # comparing the same count under its own empirical type.
    for p in (F(1, 128), F(1, 2**n)):
        chance = n*p*(1-p)**(n-1)
        ratio = (n*p)*((1-p)*F(n, n-1))**(n-1)
        assert chance >= ratio/(n+1)**2
        if p == F(1, 2**n):
            assert chance <= n*p
    assert F(127, 128)**n > F(1, 2**(n//8))  # zero rare cells


if __name__ == "__main__":
    for noise in (F(0), F(1, 128), F(1, 4), F(1, 2)):
        print("private flip, joint label TV", noise, freeze(noise))
    for a, b in product(range(17), ("x", "s")):
        exchange(F(a, 16), b)
    for k in range(2, 24):
        correction(k)
    for n in (16, 32, 64, 256):
        boundary(n)
    print("34 directional controls, 22 support corrections, 4 boundary sizes")
