"""A closed-form alternative to nullspace searches for the tag perturbations."""
from fractions import Fraction as Q
from itertools import product


def check(m):
    B = Q(81, 100)
    n = 9*m
    c = Q(1, 20*(2*n+1))
    low = [Q(4, 5)+(2*j+1)*c for j in range(n)]
    v = [x+c for x in low]
    levels = low+[B/x for x in v]
    w = Q(1, 8*n)
    raw = [[B-x*y for y in levels] for x in levels]
    K = [[max(g, 0) for g in row] for row in raw]
    D = [[int(g > 0) for g in row] for row in raw]
    moments = [[1]*(2*n), levels, list(map(sum, K)), list(map(sum, D))]
    modes = []
    for start in range(0, n, 9):
        a, b, d = v[start:start+3]
        ratio = (1/a+1/b)/(1/b+1/d)
        z = {start+j: t for j, t in enumerate(
            [1, -2-ratio, 1+2*ratio, -ratio])}
        for j, coeff in enumerate([1, -3, 3, -1], start+2):
            z[n+j] = v[j]*coeff/(2*ratio*B*c)
        for row in moments:
            assert sum(row[j]*u for j, u in z.items()) == 0
        modes.append(z)

    def pair(x, y, matrix):
        return sum(u*v*matrix[i][j] for i, u in x.items() for j, v in y.items())

    delta = w/(2*max(abs(t) for z in modes for t in z.values()))
    slope = Q(15, 16)+w*w*sum(moments[3])
    rho = delta**2/slope
    assert 0 < delta <= Q(1, 1000)
    assert rho < min(Q(1, 20000*m), min(abs(x) for row in raw for x in row))
    d2 = B-Q(2, 5)+w*w*sum(max(-x, 0) for row in raw for x in row)-delta**2
    mu = w*sum(levels)
    assert (mu+Q(3, 8))**2 < d2 < (mu+Q(3, 4)*Q(63, 100))**2
    base = Q(15, 16)*B - d2 + mu**2 + w*w*sum(moments[2])
    for i, j in product(range(m), repeat=2):
        x, y = modes[i], modes[j]
        excess = base + delta**2 * pair(x, y, K)
        if i != j:
            excess -= rho * (slope + delta**2*pair(x, y, D))
        assert excess == Q(2, 5)
    return m*m


if __name__ == "__main__":
    print("exact class pairs", sum(map(check, [2, 4, 7, 11])))
