"""Exact adverse tests for one-sided negativity and the norm transport."""
from itertools import product
from math import prod


def gip(z):
    active = z[0]
    for a in z[1:]:
        active &= a
    return active.bit_count() % 2


def omit(z, i):
    return z[:i]+z[i+1:]


def features(z):
    # Nonlinear functions of every other column, with signed coefficients.
    def cost(other):
        return (sum(x*x for x in other)+prod(x+1 for x in other)) % 7

    return (1, *z, sum((-1)**i*cost(omit(z, i)) for i in range(len(z))),
            int(z[0] != 0)-1)


def check(h, n):
    q = 1 << h
    words = list(product(range(1 << n), repeat=h))
    N = len(words)
    output = {z: features(z) for z in words}
    bits = list(product((0, 1), repeat=h))
    even = [v for v in bits if sum(v) % 2 == 0]
    odd = [v for v in bits if sum(v) % 2]
    target = {z for z in words if output[z][-1] < 0}
    assert all(not gip(z) for z in target)
    box_mass = 0
    seen = 0
    for x, y in product(words, repeat=2):
        def point(v):
            return tuple((x, y)[c][i] for i, c in enumerate(v))

        left = [point(v) for v in even]
        right = [point(v) for v in odd]
        for i in range(len(output[x])):
            assert sum(output[z][i] for z in left) == sum(output[z][i] for z in right)
        if all(z in target for z in left):
            seen += 1
            assert not all(gip(z) for z in right)
        box_mass += (-1)**sum(gip(z) for z in left+right)
    assert box_mass*q**n == (q-2)**n*N*N
    assert seen*N**q >= N*N*len(target)**q
    # The negative slab cannot exceed sqrt(2) times epsilon^(1/q).
    assert len(target)**(q*q)*q**n <= N**(q*q)*2**(q*q//2)*(q-2)**n
    # Add the common saturated segment and flip a fixed parity offset.
    # All other corners of each new box through a forbidden point are genuine.
    reached = 0
    for z in words:
        if gip(z):
            continue
        y = tuple((a << 1)+1 for a in z)
        rows = []
        for mask in bits[1:]:
            x = tuple(a ^ c for a, c in zip(y, mask))
            assert (gip(x) ^ 1) == 1
            rows.append(((-1)**(sum(mask)+1), features(x)))
        assert all(sum(w*v[i] for w, v in rows) == a for i, a in enumerate(features(y)))
        reached += 1
    return N*N, seen, reached


def threshold(h, b):
    # Direct integer sufficient bound for the union and squared-norm tests.
    # Use exp(-t) <= 2^(-t), s,kappa <= 2^e and N+1 <= 2^e.
    q = 1 << h
    e = b//(100*q**3)
    assert e >= 20
    assert 1+e-2*b//q**3 <= -6  # one-sided exception
    assert 5*e+4-h*b <= -6       # rows inside D
    assert 5*e+4+4*h-2*b//q**2 <= -6  # transport error
    assert 2*b//q**2 >= 6
    return e


if __name__ == "__main__":
    for h, n in ((2, 3), (3, 2), (4, 1)):
        print("h, segments, boxes, slab cases, reaches", h, n, *check(h, n))
    for h in (3, 5, 8):
        print("h, budget exponent", h, threshold(h, 4096*(1 << (3*h))))
