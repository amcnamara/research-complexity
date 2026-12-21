"""Exact algebra checks for dense Gaussian records and rare unary reports."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mv(a, x):
    return tuple(dot(row, x) for row in a)


def offdiag(a):
    return tuple(tuple(x if i != j else 0 for j, x in enumerate(row))
                 for i, row in enumerate(a))


def score_test(L):
    # Integer L, possibly rectangular or rank deficient.
    lt = tuple(zip(*L))
    n = len(lt)
    K = tuple(tuple(dot(x, y) for y in lt) for x in lt)
    J = offdiag(K)
    tr = sum(K[i][i] for i in range(n))
    h = tuple(range(-2, n-2))
    words = list(product([-1, 1], repeat=n))
    D = max(dot(x, mv(K, x)) for x in words)
    S = max(abs(dot(x, mv(J, x))) for x in words)
    assert S <= D
    count = 0
    for x in words:
        assert sum(map(abs, mv(J, x))) <= 2*S
        assert sum(map(abs, mv(K, x))) <= D
    for z in product([-2, 0, 3], repeat=len(L)):
        field = tuple(u+v for u, v in zip(h, mv(lt, z)))
        conditioned = {}
        for x in words:
            y = tuple(a-b for a, b in zip(z, mv(L, x)))
            observation = -dot(y, y)
            residual = 2*sum((-1)**(j//3)*prod(x[j:j+3]) for j in range(0, n, 3))
            target = dot(x, mv(J, x))+2*dot(x, h)+residual
            assert target + observation == 2*dot(x, field)+residual-tr-dot(z, z)
            # All scores doubled. Test a dense competing score after observation.
            competitor = sum((i+1)*(j+1)*x[i]*x[j] for i, j in combinations(range(n), 2))
            conditioned[x] = competitor + observation
            count += 1
        for degree in range(3, n+1):
            for face in combinations(range(n), degree):
                assert sum(v*prod(x[i] for i in face) for x, v in conditioned.items()) == 0
    return count


def reports(bias, power):
    # t = exp(rho). The base score includes dense signed pair interactions.
    t = Q(bias)
    p = 1-t**-8
    n = 6
    words = list(product([-1, 1], repeat=n))
    h = (power, 0, -1, 0, -power, 0)
    cells = defaultdict(dict)
    v = ((-1, 1, -1), (1, 1, -1))
    corrected = {}
    total = hits = 0
    for x in words:
        background = Q(2)**(dot(h, x)+sum((-1)**(i*j)*x[i]*x[j]
                                             for i, j in combinations(range(n), 2)))
        tilts = prod(x[:3])-prod(x[3:])
        flags = [int(x[3*i:3*i+3] == corner) for i, corner in enumerate(v)]
        w = background*t**tilts
        total += w
        hits += w*sum(flags)
        residual = 0
        for i, row in enumerate(v):
            a, b, c = (u*y for u, y in zip(row, x[3*i:3*i+3]))
            residual -= 1+a+b+c+a*b+b*c+c*a
        assert residual == tilts-8*sum(flags)
        corrected[x] = background*t**residual
        for k in product(*(range(f+1) for f in flags)):
            cells[k][x] = w*p**sum(k)*(1-p)**(sum(flags)-sum(k))
    assert sum(sum(cell.values()) for cell in cells.values()) == total
    for k, cell in cells.items():
        assert len(cell) == 2**(n-3*sum(k))
        for x, w in cell.items():
            assert w == corrected[x]*(t**8-1)**sum(k)
    return hits/total, sum(map(len, cells.values()))


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    matrices = [((1, -1, 2, 3, 0, -2),),
                ((1, 0, 1, -1, -1, 1), (1, 2, 0, 2, 0, 1), (1, 0, 1, -1, -1, 1))]
    print("Gaussian score cancellations", sum(map(score_test, matrices)))
    num = 0
    for ratio in (Q(1001, 1000), Q(5, 4)):
        rates = []
        for power in (1, 10, 100):
            rate, cases = reports(ratio, power)
            rates.append(rate)
            num += cases
        assert rates[0] > rates[1] > rates[2]
    print("rare report atoms", num)
