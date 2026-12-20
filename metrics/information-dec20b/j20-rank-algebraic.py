"""Algebraic split and unblocking controls, using the standard library."""
from fractions import Fraction as F
from itertools import product

# a+b*sqrt(5)
one = (F(1), F(0))
root = (F(0), F(1))


def mul(x, y):
    return x[0]*y[0]+5*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(x, c):
    return x[0]*c, x[1]*c


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def dependent():
    # Cartesian roots x,y for the same polynomial. The desired tuple
    # chooses x=sqrt(5), y=-sqrt(5); x-y has spurious zeros.
    theta = set()
    zeros = 0
    for u, v in product((-1, 1), repeat=2):
        x, y = scale(root, u), scale(root, v)
        t = add(x, scale(y, 2))
        theta.add(t)
        z = add(scale(mul(mul(t, t), t), F(1, 30)), scale(t, F(-7, 6)))
        assert z == x and scale(add(t, scale(z, -1)), F(1, 2)) == y
        zeros += x == y
    assert len(theta) == 4 and zeros == 2
    return len(theta), zeros


def emission(s, y):
    return F(1, 2), F(99*s*y, 600)


def leaf(s, word):
    a = one
    for y in word:
        a = mul(a, emission(s, y))
        s = -s
    return a


def rational(word):
    # M=[[1,2],[2,-1]], X=(aI+bM)/2. Measure M, emit with clean
    # probabilities 1/2 + s*y*sqrt(5)/6, prepare opposite eigenstate.
    a, b = F(1), F(0)
    for y in word:
        t = F(99*y, 600)
        a, b = a/2+5*t*b, -b/2-t*a
    return a, b


def cycle():
    count = 0
    for n in range(11):
        for word in product((-1, 1), repeat=n):
            val = scale(add(leaf(1, word), leaf(-1, word)), F(1, 2))
            assert val == (rational(word)[0], 0)
            for s in (-1, 1):
                # All two-letter components preserve the starting line.
                a = one
                for j in range(0, n, 2):
                    a = mul(a, leaf(s, word[j:j+2]))
                assert a == leaf(s, word)
                for t in (-1, 1):
                    assert mul(emission(s, t), leaf(-s, word)) == leaf(s, (t,)+word)
            count += 1
    # Compression of the odd-length prefix back to the starting line
    # gives zero mass since the two projectors are orthogonal.
    # P_s=(I+s*M/sqrt(5))/2, and tr(M^2)=10.
    for s, y in product((-1, 1), repeat=2):
        overlap = (2+F(s*(-s)*10, 5))/4
        assert scale(emission(s, y), overlap) == (0, 0) != emission(s, y)
    assert leaf(1, (1,)) != (F(1, 2), 0)
    return count


def nonorthogonal():
    # Identity channel, two rank-one matrices with trace overlap 1/2.
    P = F(1), F(0), F(0)  # diagonal, off diagonal, other diagonal
    Q = F(1, 2), F(1, 2), F(1, 2)
    assert P[0]*Q[0]+2*P[1]*Q[1]+P[2]*Q[2] == F(1, 2)
    for k in (2, 5, 32, 512):
        w = F(1, 2**k)
        a, b = -w, 1-w
        X = tuple(w*p+(1-w)*q for p, q in zip(P, Q))
        H = tuple(p-q for p, q in zip(P, Q))
        for t in (a-1, a, a/2, 0, b/2, b, b+1):
            x = tuple(p+t*h for p, h in zip(X, H))
            assert x[0]*x[2]-x[1]**2 == (t-a)*(b-t)/2
            if t == a:
                assert x == Q
            if t == b:
                assert x == P
        assert tuple((b*q-a*p)/(b-a) for p, q in zip(P, Q)) == X
    return 28


def stationarize():
    # Two hidden 2-cycles. Starting phase masses are not stationary.
    # Every state in the first cycle emits 0 and in the second emits 1.
    mu = F(1, 3), F(0), F(2, 3), F(0)
    A = lambda r: (r[1], r[0], r[3], r[2])
    nu = tuple((x+y)/2 for x, y in zip(mu, A(mu)))
    gamma = tuple(-x/2 for x in mu)
    assert A(nu) == nu
    assert tuple(x+y-z for x, y, z in zip(mu, gamma, A(gamma))) == nu
    assert sum(nu[:2]) == sum(mu[:2]) == F(1, 3)
    return nu


if __name__ == "__main__":
    print("separated parameters, spurious denominator zeros", dependent())
    print("periodic words", cycle())
    print("nonorthogonal pencil checks", nonorthogonal())
    print("stationary mixture", stationarize())
