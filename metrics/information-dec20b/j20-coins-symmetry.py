"""Finite controls for hidden tables. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, pi
from cmath import exp


def hidden(n):
    # BSC(1/4), uniform X. Reveal both first bits plus the two full margins.
    # Bob flips the first report y iff its partner x is one.
    # Record 11 count at fixed margins. Use an integer denominator 8^n.
    counts = Counter()
    margins = Counter()
    pooled = Counter()
    fibers = Counter()
    for a, b, c in product(range(n), repeat=3):
        d = n - 1 - a - b - c
        if d < 0:
            continue
        mass = comb(n-1, a)*comb(n-1-a, b)*comb(n-1-a-b, c)*3**(a+d)
        for x, y in product(range(2), repeat=2):
            w = mass * (3 if x == y else 1)
            l = (c+d+x, b+d+y)
            k = d + x*y
            counts[l, x, y, k] += w
            fibers[l, x, y] += w
            pooled[l, k] += w
            margins[l] += w
    assert sum(margins.values()) == 8**n
    tv = F(0)
    joint = Counter()
    true = Counter()
    sampled = Counter()
    for (l, k), w in pooled.items():
        for x, y in product(range(2), repeat=2):
            u = counts[l, x, y, k]
            v = F(w*fibers[l, x, y], margins[l])
            tv += abs(u-v)
            # Allow formal negative counts on failure. The theorem only
            # compares the formal tables before applying a reserve.
            delta = x*(1-2*y)
            key = (l[0], l[1]+delta, k+delta)
            true[key] += u
            sampled[key] += v
            joint[l, x, y] += v
    assert joint == fibers
    shifted = sum(abs(sampled[t]-true[t]) for t in sampled.keys() | true.keys())
    assert shifted <= tv
    return float(tv/(2*8**n)), float(shifted/(2*8**n))


def two_copy(n):
    # Full column rank binary output. One transcript rectangle, arbitrary
    # global response including an observation-dependent cyclic shift.
    words = list(product(range(2), repeat=n))
    def channel(x, y):
        return F(3**sum(a == b for a, b in zip(x, y)), 4**n)
    def output(y):
        shift = sum(y) % n
        return y[shift:] + y[:shift]
    def phase(x, z, t):
        return exp(1j*t*sum(a*b for a,b in zip(x,z)))
    yy = [(y, output(y)) for y in words if sum(y) % 3]
    py = {(x,y): float(channel(x,y)) for x in words for y,z in yy}
    for j in range(1, 17):
        t = 2*pi*j/17
        r = [sum(py[x,y]*phase(x,z,t) for y,z in yy) for x in words]
        lhs = abs(sum(v for v,x in zip(r,words) if x[0]) / len(words))**2
        second = sum(abs(v)**2 for v in r) / len(words)
        expansion = 0j
        bound = 0.
        for (y,z),(yp,zp) in product(yy,repeat=2):
            val = 1+0j
            for a,b,c,d in zip(y,yp,z,zp):
                val *= sum((3 if x == a else 1)*(3 if x == b else 1)
                           * exp(1j*t*x*(c-d)) for x in (0,1))/32
            expansion += val
            bound += abs(val)
        assert abs(second-expansion) < 1e-11
        assert lhs <= second + 1e-11 and second <= bound + 1e-11
    return 16*len(yy)**2


def perturb(n):
    # A symmetric, positive alternative on the same BSC. Its product of
    # centered residuals tests (6), including lattice frequencies.
    words = list(product(range(2), repeat=n))
    for j in range(17):
        t = 2*pi*j/17
        vals = [[1, 1j], [1, 1j*exp(1j*t)]]
        alt = 0j
        for x,y in product(words,repeat=2):
            mass, phase = 1., 1+0j
            for a,b in zip(x,y):
                mass *= (1 if a == b else -1)/8
                phase *= vals[a][b]
            alt += mass*phase/2
        base = sum(max(0,1-abs((3*vals[x][x]+vals[x][1-x])/4)**2)**.5
                   for x in (0,1))/2
        assert abs(alt) <= base**n/2 + 1e-11
    return 17


if __name__ == "__main__":
    errors = [hidden(n) for n in (4, 8, 16, 32, 64)]
    print("hidden and edited table TV", errors)
    assert errors[-1][0] < errors[0][0] and errors[-1][1] < errors[0][1]
    print("two-copy pairs", sum(two_copy(n) for n in range(2, 6)))
    print("centered transforms", sum(perturb(n) for n in range(2, 6)))
