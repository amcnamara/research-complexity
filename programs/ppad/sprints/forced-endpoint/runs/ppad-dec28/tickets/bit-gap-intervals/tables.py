"""Direct binomial replay of the finer certificate and the two small caps."""
from itertools import product
from math import comb
from pathlib import Path
import re


def terms(name):
    text = Path(__file__).with_name('Eleven.lean').read_text()
    body = text.split(f'def {name} : List Triple :=', 1)[1].split(']', 1)[0]
    return [tuple(map(int, row.split(','))) for row in re.findall(r'\(([0-9,]+)\)', body)]


def check(name, N, h, u, v, s, number, degree):
    L = terms(name)
    assert len(L) == len(set(L)) == number and max(map(sum, L)) == degree
    C = [[comb(x, i*h) % 2 for i in range(degree+1)]
         for x in range((N+max(u, v, s))*h+1)]
    cases = 0
    for k in range(1, N*h+1):
        for B in range(k):
            F = k-1-B
            X, Y = C[B+u*h], C[F+v*h]
            for A in range(k+1):
                D = A-F
                if 3*abs(2*D-1) < 2*k-1:
                    continue
                assert D-1+s*h >= 0
                Z = C[D-1+s*h]
                assert sum(X[i]*Y[j]*Z[l] for i, j, l in L) % 2 == int(D > 0)
                cases += 1
    return cases


def small():
    cases = 0
    for k in (1, 2, 3):
        for A, B in product(range(k+1), range(k)):
            if 3*min(A+B, 2*k-1-A-B) > 2*k-1:
                continue
            if k-A > 0:  # a left positive can be listed
                assert (comb(B, 2)+A*B) % 2 == int(A+B >= k)
                cases += 1
            if k-1-B > 0:  # a right negative can be listed
                assert comb(A, 2) % 2 == int(A+B >= k)
                cases += 1
    return cases


def envelopes():
    tested = 0
    for q in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        for n in range(2*q+1, 4*q+1):
            real = 2*((2*n-1)//3)
            lo = 3*q if n <= 3*q else 4*q
            hi = 3*q if 4*n <= 11*q or n == 12 else 7*q//2 if n <= 3*q else 4*q
            for binary in {lo, hi}:
                assert (binary > real) == (4*n <= 9*q)
                assert (binary == real) == (4*n == 9*q+4 or n == 3*q+1)
                assert 4*binary > 3*real and 8*binary <= 9*real+6
                assert 5*binary <= 6*real and (5*binary == 6*real) == (n == 9)
                tested += 1
    return tested


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    print(small(), 'small supply cases')
    print(check('atSix', 6, 1, 6, 0, 7, 12, 6), 'cap-six profiles')
    print(check('atTwelve', 12, 1, 0, 8, 13, 33, 12), 'cap-twelve profiles')
    print(sum(check('terms', 11, h, 0, 8, 14, 63, 12) for h in (1, 2, 4, 8)),
          'finer profiles')
    print(envelopes(), 'degree envelope endpoints')
