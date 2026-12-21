"""Finite checks for the signed tanh criterion. Python 3.13 standard library."""
from fractions import Fraction as Q
from math import exp, tanh
from random import Random


def walsh(x):
    f = x.copy()
    step = 1
    while step < len(f):
        for i in range(0, len(f), 2*step):
            for j in range(i, i+step):
                a, b = f[j], f[j+step]
                f[j], f[j+step] = a+b, a-b
        step *= 2
    return f


def checks():
    n, beta = 512, 2
    # P_ij = f[i xor j]/n, exactly diagonalized by Walsh characters.
    for tag, modes in [
        ("disjoint", range(0, n, 16)),
        ("dense", Random(20261221).sample(range(n), 31))
    ]:
        mask = [int(i in modes) for i in range(n)]
        f = walsh(mask)
        assert walsh(f) == [n*x for x in mask]
        assert sum(x*x for x in f) == n*len(modes)
        if tag == "dense":
            assert all(f) and min(f) < 0
        else:
            assert sum(bool(x) for x in f) == 16
        d = Q(f[0], n)
        assert d <= Q(1, 16)
        t = [0.] + [tanh(-beta*x/n) for x in f[1:]]
        top = max(walsh(t))
        row = sum(map(abs, t))
        assert top <= beta*d + beta**3*d**2 <= Q(5, 16)
        assert row > 1
        print(tag, "lambda_max", top, "absolute row sum", row)

    # P = I - 11^T/m on m coordinates, zero elsewhere.
    m = 32
    assert (m-1)*tanh(beta/m) > 1

    # One implementation of dyadic logistic rounding, eta <= 2^-b.
    for b in (4, 8, 16, 32):
        for i in range(2*b+5):
            u = Q(i, 2)
            if u >= b+1:
                p = Q(0)
            else:
                term = y = Q(1)
                for j in range(1, 8*(b+1)+1):
                    term *= u/j
                    y += term
                p = 1/(1+y)
            p = Q((2**(b+1)*p)//1, 2**(b+1))
            assert abs(float(p)-1/(1+exp(float(u)))) <= 2.**(-b)
    print("concentrated projection and 140 logistic values passed")


if __name__ == "__main__":
    checks()
