"""Exact transcript checks for the stochastic asymmetric control."""
from fractions import Fraction as F
from itertools import product

bits = (0, 1)
pairs = list(product(bits, repeat=2))
A = ((1, 0), (F(2, 3), F(1, 3)))
C = ((F(1, 3), F(2, 3)), (0, 1))
ones = (0, 0, 0, 1)
announced = {(0, 0): (0, F(3, 14), F(3, 14), F(4, 7)),
             (0, 1): ones, (1, 0): ones, (1, 1): ones}
causal = {(0, 0): (0, F(19, 135), F(2, 9), F(86, 135)),
          (0, 1): (0, F(19, 135), 0, F(116, 135)),
          (1, 0): ones, (1, 1): ones}


def transcript_error(D, x, continuation):
    goal = [C[x][a]*C[continuation[a]][b] for a, b in pairs]
    out = [sum(A[x][y]*A[continuation[a]][z]*D[y, z][2*a+b]
               for y, z in pairs) for a, b in pairs]
    assert sum(out) == sum(goal) == 1
    return sum(abs(u-v) for u, v in zip(out, goal))/2


def control():
    for D in (announced, causal):
        assert all(min(v) >= 0 and sum(v) == 1 for v in D.values())
    for y in bits:
        assert sum(causal[y, 0][:2]) == sum(causal[y, 1][:2])
    fixed = [transcript_error(announced, x, (s, s)) for x, s in pairs]
    seq = [transcript_error(causal, x, j) for x in bits for j in pairs]
    assert max(fixed) == F(4, 21)
    assert max(seq) == F(26, 135)
    assert max(seq)-max(fixed) == F(2, 945)
    print("announced", *(str(x) for x in fixed))
    print("sequential", *(str(x) for x in seq))


def sample():
    # Whatever the first bit and selected site, the unused continuation
    # state count is the word total minus the two selected states.
    tests = 0
    for x in product(bits, repeat=6):
        for i, j in product(range(len(x)), repeat=2):
            if i == j:
                continue
            left = [x[t] for t in range(len(x)) if t not in (i, j)]
            assert sum(left) == sum(x)-x[i]-x[j]
            assert abs(F(sum(left), len(left))-F(sum(x), len(x))) <= F(2, len(x))
            tests += 1
    print("unused continuation comparisons", tests)


if __name__ == "__main__":
    control()
    sample()
