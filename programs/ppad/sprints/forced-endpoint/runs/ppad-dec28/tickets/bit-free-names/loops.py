"""Print-multiplicity test of the conditional binomial trace identity."""
from fractions import Fraction
from itertools import product
from math import comb, perm, lgamma, log, log1p, exp
from moments import rows, bit


def w(n):
    return sum(perm(n, arity) * 2**(2**arity) for arity in range(4))


def transition(k):
    a = w(k)
    result = []
    for i in range(k+1):
        p = Fraction(a-w(k-i), 2*a)
        result.append([comb(k, j)*p**j*(1-p)**(k-j) for j in range(k+1)])
    return result


def trace2(k):
    mat = transition(k)
    assert all(sum(r) == 1 for r in mat)
    assert all(mat[i][j]*mat[j][i] <= mat[i][i]*mat[j][j]
               for i, j in product(range(k+1), repeat=2))
    return sum(mat[i][j]*mat[j][i] for i, j in product(range(k+1), repeat=2))


def enumerate_small(k):
    # Independently sum over pairs of complete conditioned functions.
    outputs = {f: n for f, n in rows(k).items() if bit(f, 0) == 0}
    assert sum(outputs.values())*2 == w(k)
    num = den = 0
    for functions in product(outputs, repeat=2*k):
        times = 1
        for f in functions:
            times *= outputs[f]
        count = 0
        for u in range(1 << k):
            v = sum(bit(f, u) << j for j, f in enumerate(functions[:k]))
            count += all(bit(f, v) == bit(u, j) for j, f in enumerate(functions[k:]))
        num += times*count
        den += times
    return Fraction(num, den)


def approx_trace(k):
    result = 1.0  # weight zero
    a = w(k)
    for i in range(1, k+1):
        p = (a-w(k-i))/(2*a)
        result += exp(lgamma(k+1)-lgamma(i+1)-lgamma(k-i+1)
                      + i*log(p) + (k-i)*log1p(-p))
    return result


if __name__ == '__main__':
    for n in [1, 2, 4, 8, 16, 32]:
        t2 = trace2(n)
        if n <= 2:
            assert t2 == enumerate_small(n)
        print('k', n, 'E[tails]', round(float(t2), 6), 'trace', round(approx_trace(n), 6))
    for n in [100, 1000, 10000, 100000]:
        print('k', n, 'numerical trace', round(approx_trace(n), 6))
