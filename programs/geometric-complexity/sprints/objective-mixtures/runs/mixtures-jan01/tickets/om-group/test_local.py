"""Exact basis expansion on a small direct mixture and a signed dependence."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def dot(xs, ys):
    return sum(a*b for a, b in zip(xs, ys, strict=True))


def expansion(block, tail, target, c, b, ref, ref_min, K, scale, delta):
    # block entries and c are divided by their reference scores.
    r = len(block)
    M = 4*r
    mean = sum(block)/r
    assert all((1-delta)*scale <= x <= (1+3*delta)*scale for x in block)
    assert all(-1 <= a <= 1 for a in c) and sum(c) >= F(1, 2)
    shared = 2*K*sum(tail)/ref_min
    assert shared <= scale/25
    functions = [M*z-(M-1)*mean-shared for z in block]
    weights = [a/M + (M-1)*sum(c)/(M*r) for a in c]
    later = [a + 2*K*(ref/ref_min)*sum(c) for a in b]
    assert min(functions+weights+later) >= 0
    assert sum(weights) == sum(c)
    assert target == ref*dot(c, block) + dot(b, tail)
    assert target == ref*dot(weights, functions) + dot(later, tail)


def direct():
    # In the one-label-mask model the eight possible loss forms are all
    # subset sums of the three probabilities. The first selected column
    # is p1+p3. Representing p1 therefore costs a negative tail initially.
    K = factorial(3)
    delta = F(1, 300)
    n = 0
    for a, t in product(range(-8, 9), range(9)):
        u = F(1)
        v = 1+delta*a/10
        w = t*delta/(10*K)
        for s, mode, x, y, z in product((0, 1), repeat=5):
            f, g, h = (mode-s*mode+(s-mode)*i for i in (x, y, z))
            target = f*u+g*v+h*w
            if f+g:
                ref = F(f+g)
                expansion((u+w, v), (w,), target, (f/ref, g/ref), (h-f,),
                          ref, F(1), K, u, delta)
            elif h:
                expansion((w,), (), target, (F(1),), (), F(1), F(1), K, w, delta)
            else:
                assert target == 0
            # All identities scale by 1/(u+v+w) back to the simplex.
            n += 1
    return n


def signed():
    # The four integer columns over the first three positions have
    # normalized reference 3, a parallelogram with equal basis volumes.
    # The last column is the first minus second plus third, minus tail.
    K = factorial(4)*2**4
    delta = F(1, 400)
    n = 0
    for i, j, k, l in product(range(-3, 4), range(-3, 4), range(-3, 4), range(5)):
        x, y, z = (1+delta*t/4 for t in (i, j, k))
        w = l*delta/(5*K)
        block = ((2*x+y+w)/3, (x+2*y)/3, (y+2*z)/3)
        target = x+2*z
        expansion(block, (w,), target, (F(1), F(-1), F(1)), (-1,),
                  F(3), F(3), K, F(1), delta)
        n += 1
    return n


if __name__ == "__main__":
    print("direct displayed-word checks", direct())
    print("signed block and signed tail checks", signed())
