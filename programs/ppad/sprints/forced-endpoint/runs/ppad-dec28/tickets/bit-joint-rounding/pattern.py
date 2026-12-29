"""Finite rational tests of the local lemma in pattern.md."""

from fractions import Fraction as F
from itertools import product
from math import lcm


def stride_test():
    accepted = [0, 0, 0]
    e = F(1, 8)
    for a, b, delta in product(range(-8, 9), range(-24, 25), range(-1, 2)):
        u = [F(a + b*i, 16) + F(delta*i*(i-1), 1000) for i in range(4)]
        v = list(map(round, u))
        if any(abs(x - y) > 2*e for x, y in zip(u, v)):
            continue
        beta = u[1] - u[0]
        err, t = min((abs(i*beta - round(i*beta)), i) for i in (1, 2))
        assert err <= F(1, 3)
        r = max(abs(u[i+t] - u[i] - t*beta) for i in range(4-t))
        assert 4*e + r + F(1, 3) < 1
        assert all(v[i+t] - v[i] == round(t*beta) for i in range(4-t))
        assert v[3] - v[1] == v[2] - v[0]
        accepted[t] += 1
    assert all(accepted[1:])
    print("Local windows by stride", accepted[1:])


def profile(p, e, H):
    T = lcm(*range(1, H+1))
    D = 4*T
    assert 4*e + F(1, H+1) < 1 and (2+F(T, D))*e < F(1, 2)
    I = range(-D, D+1)
    z = {w: round(p(w)) for w in I}
    assert z[0] == 0 and all(abs(p(w)-z[w]) <= e for w in I)
    v = {w: z[w+1]-z[w] for w in range(-D, D)}
    A = v[T]-v[0]
    assert all(v[w+T]-v[w] == A for w in range(-D, D-T))
    B = 2*z[T]-A*T
    assert A*T == z[T]+z[-T] and B == z[T]-z[-T] and (A, B) != (T, 0)
    C = {w: 2*T*z[w]-A*w*w-B*w for w in I}
    assert C[0] == 0 and all(C[w] == C[w % T] and abs(C[w]) < T for w in I)
    for i in range(T):
        x = F(i, D)
        weights = (x*(x-1)/2, 1-x*x, x*(x+1)/2)
        assert sum(map(abs, weights)) == 1+x-x*x <= 1+F(T, D)
        value = sum(a*z[w] for a, w in zip(weights, (-D, 0, D)))
        assert value == F(A*i*i+B*i, 2*T)
        real = sum(a*p(w) for a, w in zip(weights, (-D, 0, D)))
        assert abs(p(i)-real) + (2+F(T, D))*e < F(1, 2)
        assert abs(z[i]-value) < F(1, 2)
    print("T, A, B and distinct remainders", T, A, B, sorted(set(C.values())))
    return set(C.values())


if __name__ == "__main__":
    stride_test()
    assert profile(lambda w: w*w+F(w**3, 10000), F(1, 8), 2) == {0}
    assert profile(lambda w: F(w*(w-1), 2), F(1, 8), 2) == {0}
    assert profile(lambda w: F(w*w, 5), F(1, 5), 5) == {-24, 0, 24}
