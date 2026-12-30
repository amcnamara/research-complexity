"""Integer-grid column checks and the adaptive upper-set estimate."""
from fractions import Fraction
from itertools import product
from math import exp
from random import Random


def fold(a, b, sign, bound):
    x, y = 2*a+sign, 2*b
    length = 1
    while length < 2*bound+1:
        length *= 2
    answer = 0
    center = 0
    while True:
        u, v = x-center, y-center
        answer += max(u, 0)*max(-v, 0) + max(-u, 0)*max(v, 0)
        x, y = abs(u), abs(v)
        assert max(x, y) <= length
        if length == 2:
            break
        length //= 2
        center = length
    assert abs(x-y) == 1
    assert answer == (a-b)**2+sign*(a-b)
    return answer


def scalar(a, b, x, y, bound, norm):
    # Both row and column coefficients use the same upper bound in these tests.
    value = 0
    for i, j in product((-1, 1), repeat=2):
        assert norm+i*x >= 0 and norm+j*y >= 0
        value += (norm+i*x)*(norm+j*y)*fold(a, b, i*j, bound)
    assert value % 4 == 0
    return value//4


def middle(values):
    a, b, c, d = values
    return [a+d, a, b-d, c-a, d, a+b, c+d], [a-d, b+d, c+a, a-b, c-d, b, c]


def check_grid():
    # Two selectors and two labels on each side, in units of the level spacing.
    rng = Random(193)
    tests = 0
    for levels in [2, 3, 5, 17]:
        for _ in range(300):
            X = [rng.randrange(levels) for _ in range(4)]
            V = [rng.randrange(levels) for _ in range(4)]
            # A mixture of stars, ordinary choices, diagonals and wrong columns.
            if _ % 6 == 0:
                V = X[:]
            keys = [rng.choice([None, (0, 0), (1, 0), (0, 1), (1, 1)]) for _ in range(2)]
            A = [v for key in keys for v in (key or (0, 0))]
            a, b, c, d = A
            first = [a+d, c+d, a, d, a+b, c-a, b-d]
            u0, u1 = middle(X)
            v0, v1 = middle(V)
            B = 1+4+4*7
            deficit = B*sum((x-y)**2 for x, y in zip(X, V))
            for i, bits in product(range(3), product(range(2), repeat=4)):
                S, T = bits[:2], bits[2:]
                Y = [int(i == 0), int(i == 1)]
                u, v, w, j = [a*b for a in Y for b in T]
                third = [u+j, w-j, v+j, u+w, v-u, j, u]

                def ordinary(matrix):
                    if i == 2:
                        return 0
                    loss = 0
                    for r, k in product(range(2), repeat=2):
                        weight = 8*(matrix[2*r+k]+1)
                        right = 1 if keys[i] is None else A[2*i+r]*weight
                        loss += (weight-right)*S[r]*(1-T[k]) + right*(1-S[r])*T[k]
                    return loss

                # Grid values and errors scaled by eight for the fractional star.
                correction = 0
                for r, k in product(range(2), repeat=2):
                    correction += scalar(X[2*r+k], V[2*r+k], 1,
                                         sum(Y)*S[r]*(1-T[k]), 2*levels, 1)
                for r in range(2):
                    l, m = X[2*r:2*r+2], V[2*r:2*r+2]
                    for z in range(2):
                        correction += scalar(sum(l), sum(m), -A[2*z+r],
                                             Y[z]*S[r], 2*levels, 1)
                    correction += 2*scalar(l[0]-l[1], m[0]-m[1], 0, 0, 2*levels, 1)
                correction += sum(scalar(x, y, f, g, 2*levels, 2)
                                  for x, y, f, g in zip(u0, v0, first, third))
                correction += sum(h*scalar(x, y, 0, 0, 2*levels, 2)
                                  for x, y, h in zip(u1, v1, [1, 1, 1, 1, 1, 3, 3]))
                assert correction >= 0
                assert ordinary(X)+8*deficit == ordinary(V)+8*correction
                tests += 1
    return tests


def orders():
    # A star has probability 1/2, and each nonstar symbol 1/4.
    t = 8
    weak = [lambda i, x: x, lambda i, x: (3*i+x) % 5,
            lambda i, x: (i+x) % 2, lambda i, x: 0, lambda i, x: i*2+x]
    result = []
    for score in weak:
        sets = []
        for y in {score(i, x) for i in range(t) for x in [0, 1]}:
            B = {(i, x) for i in range(t) for x in [0, 1] if score(i, x) >= y}
            sets.append((len(B), B))
        total = 0
        for key in product([None, 0, 1], repeat=t):
            best = max([0]+[size-16*sum((i, x) in B for i, x in enumerate(key))
                            for size, B in sets])
            # U/8-J = best/16. Bound exp(1/16) from above by 16/15.
            total += 2**key.count(None)*Fraction(16, 15)**best
        result.append(total/4**t)
    assert max(result) <= 3 and exp(1/16) < 16/15
    return max(result)


if __name__ == "__main__":
    print("adaptive exponential moment upper bound", orders())
    print("grid column tests", check_grid())
