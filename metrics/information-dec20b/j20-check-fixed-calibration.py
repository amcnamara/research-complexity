"""Integer conditional phase projections, reserve averaging and header controls."""
from itertools import permutations, product
from math import comb, prod
from fractions import Fraction as F

M = 12
# 3/12 flip probability. Complex products below use exact integer pairs.
def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c)


def power(x, k):
    y = (1, 0)
    for _ in range(k):
        y = mul(x, y)
    return y


u = 3**M
v = power((3, 1), M)[0]
assert v < 0
# Common denominator 2*(u-v)*4^M; y total weight j.
def denominator(j):
    return -2*v*2**M + u*(3**j+3**(M-j))


def numerator(a, j, h):
    # a marks and h observed ones among the marks
    fair = mul(power((3, 1), a-h), power((3, -1), h))
    plus, minus = power((0, -1), h), power((0, 1), a-h)
    return tuple(-2*v*2**M*fair[i]+4**a*u*(3**(M-j)*plus[i]+3**j*minus[i])
                 for i in range(2))


def test_means():
    den = 2*(u-v)*4**M
    assert sum(comb(M, j)*denominator(j) for j in range(M+1)) == den
    for a in range(M+1):
        sums = [0, 0]
        for h, b in product(range(a+1), range(M-a+1)):
            j = h+b
            vals = numerator(a, j, h)
            assert sum(z*z for z in vals) <= (4**a*denominator(j))**2
            for i in range(2):
                sums[i] += comb(a, h)*comb(M-a, b)*vals[i]
        assert sums[1] == 0
        assert sums[0] == 2*4**M*(-v*3**a+u*power((3, 1), a)[0])


def test_pairs():
    tests = 0
    # The four classes are marked only in C, only in D, in both, in neither.
    for a in range(M-2, M+1):
        for b in range(3):
            for common in range(max(0, a+b-M), min(a, b)+1):
                cells = a-common, b-common, common, M-a-b+common
                baseline = F(0)
                for counts in product(*(range(c+1) for c in cells)):
                    j = sum(counts)
                    mult = prod(comb(c, k) for c, k in zip(cells, counts, strict=True))
                    X = numerator(a, j, counts[0]+counts[2])
                    Y = numerator(b, j, counts[1]+counts[2])
                    dot = sum(x*y for x, y in zip(X, Y, strict=True))
                    real = sum(mul(X, power((0, 1), j+r))[0] *
                               mul(Y, power((0, 1), j+r))[0] for r in range(4))
                    assert real == 2*dot
                    baseline += F(mult*dot, denominator(j))
                corr = baseline / (2*(u-v)*4**(M+a+b))
                assert abs(corr) <= F(M-a+b, 2)
                tests += 1
    return tests


def simulation():
    # Conditional header law depends on the common tape. Decision probabilities
    # are arbitrary finite values indexed by tape, slot and device.
    for device in range(3):
        direct = [F(0)]*3
        late = [F(0)]*3
        for tape, j in product(range(2), range(3)):
            jprob = F(1+((j+tape+device) % 3), 6)
            win = F(1+(7*device+2*tape+3*j) % 8, 9)
            direct[j] += jprob*win/2
            for perm in permutations(range(3)):
                late[perm[j]] += jprob*win/12
        assert all(3*x == sum(direct) for x in late)


if __name__ == "__main__":
    test_means()
    simulation()
    print("13 latent projections, 3 public relabelings tests, edited pairs", test_pairs())
