"""Rational replay without rounding the Gaussian or Radau nodes."""
from fractions import Fraction as Q
from math import comb, prod


def mul(p, q):
    u = [Q(0)] * (len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            u[i+j] += a*b
    return u


def integral(p, length=Q(1)):
    return sum(a*length**(j+1)/Q(j+1) for j, a in enumerate(p))


def at_nodes(p, nodes):
    # Remainder on the nodes. Integrate its interpolant exactly on [0,1].
    p = list(p)
    while len(p) >= len(nodes):
        c = p[-1]/Q(nodes[-1])
        for j in range(1, len(nodes)+1):
            p[-j] -= c*nodes[-j]
        assert not p.pop()
    return integral(p)


def control(k):
    r, a = divmod(k, 2)
    # Rodrigues formula in powers of x, divided by r! x^a.
    P = [(-1)**(r-i)*comb(r, i)*comb(r+a+i, r) for i in range(r+1)]
    assert sum(P) == 1
    D = r*(r+a+1)
    assert sum(j*c for j, c in enumerate(P)) == D
    assert sum(j*(j-1)*c for j, c in enumerate(P)) == D*(r-1)*(r+a+2)//2
    nodes = [0]*a+P
    for j in range(k):
        assert at_nodes([0]*j+[1], nodes) == Q(1, j+1)
    # Normalize the derivative integral to [0,1]. Positive reserve D.
    x = Q(D, D-1)
    for trial in range(3):
        b = [(i+trial) % 4 for i in range(k)]
        c = [(i*i+3*trial+2) % 7 for i in range(k)]
        y = [D*v for v in b]
        total = prod(y)
        for i in range(k):
            p = [x*c[i]]
            for j in range(k):
                if i != j:
                    p = mul(p, [y[j], x*c[j]])
            total += at_nodes(p, nodes)
        assert total == x**k * prod(c[i]+(D-1)*b[i] for i in range(k))


def individual_parameters(k):
    # Bit j in a subset selects B_j in place of A_j. One correction per
    # odd subset pays -1 there and leaves 1/k on the smaller even subset.
    weights = [Q(0)]*(1 << k)
    for subset in range(1 << k):
        if subset.bit_count() % 2 == 1:
            weights[subset] -= 1
            weights[subset & (subset-1)] += Q(1, k)
    assert weights[0] == 1
    for subset, coeff in enumerate(weights):
        if subset.bit_count() % 2 == 0:
            assert 0 <= coeff <= 1
            weights[subset] += 1-coeff
        assert weights[subset] == (-1)**subset.bit_count()
    return len(weights)


if __name__ == "__main__":
    for k in range(2, 19):
        control(k)
    # k=4, R=4 fails for common nodes. Test derivative (1-u)(u-1/4)^2.
    h = [-Q(1, 4), 1]
    obstruction = integral(mul([1, -1], mul(h, h)), Q(4, 3))
    assert obstruction < 0
    print("170 monomials, 51 products, quartic obstruction", obstruction)
    print("individual-parameter coefficients",
          sum(individual_parameters(k) for k in range(2, 15)))
