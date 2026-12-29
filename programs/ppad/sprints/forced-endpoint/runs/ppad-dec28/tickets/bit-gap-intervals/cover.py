"""Independent finite replay of the two rounded count polynomials."""
from math import comb
from itertools import product


def five(A, E, W):
    # A, E and W map an order to its binomial parity.
    return (W(6) ^ E(1)*(W(3)^W(5)) ^ E(2)*(W(3)^W(4))
            ^ E(4)*(1^W(1)) ^ A(2)*(W(3)^(E(1)^E(2))*W(1))
            ^ A(4)*W(1))


def six(A, E, W):
    return (W(6) ^ E(2)*(W(2)^W(3)^W(4)^W(5))
            ^ E(4)*(1^W(1)) ^ A(1)*E(2)*(W(2)^W(3))
            ^ A(2)*(W(1)^W(5)^E(1)*W(3)) ^ A(4)*W(1))


def evaluate(n, A, E, D, h):
    # Direct integer binomials, no rounding or digit test.
    def C(x):
        assert x >= 0
        return lambda i: comb(x, h*i) % 2

    if n == 5:
        return five(C(A+6*h), C(E+6*h), C(D-1+5*h))
    return six(C(A), C(E+4*h), C(D-1+7*h))


def check(n):
    forced = set()
    for x, y, z in product(range(n), repeat=3):
        if x+y < n and z <= x and x+y <= 3*z+2 and y <= 2*x+1:
            forced.add((x, y, z+1))
            forced.add((y, x, -z))
    for a, e, d in forced:
        assert evaluate(n, a, e, d, 1) == int(d > 0)
    assert len(forced) == {5: 50, 6: 78}[n]
    cases = tie = supplied = 0
    for h in (1, 2, 4, 8, 16):
        seen = set()
        for k in range(1, n*h):
            T = 2*k-1
            for A, F in product(range(k+1), range(k)):
                E, B = k-A, k-1-F
                D = A-F
                if 3*abs(2*D-1) < T:
                    continue
                rounded = A//h, E//h, 1+(D-1)//h
                assert rounded in forced
                seen.add(rounded)
                assert evaluate(n, A, E, D, h) == int(D > 0)
                cases += 1
                tie += (3*abs(2*D-1) == T)
                supplied += sum(x > 0 for x in (A, E, B, F))
        if h >= 8:
            assert seen == forced
    print('N', n, len(forced), 'rounded rows,', cases, 'promised profiles,',
          tie, 'ties at the margin,', supplied, 'compatible supply types')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n in (5, 6):
        check(n)
