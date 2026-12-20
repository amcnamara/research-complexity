"""Exact positive-table reduction and adaptive sign controls."""
from fractions import Fraction as F
from itertools import product
from math import comb, pi, sqrt


def rectangle_table():
    # Alternating increments on two rectangles with reference column two.
    p = [[F(a, 20) for a in row] for row in ((3, 5, 2), (2, 4, 4))]
    b, c, t = F(1, 10), F(8), F(1, 16)
    tables = {}
    checks = 0
    for j, i in product(range(3), range(4)):
        u = [F(j-1, 8), F(i-2, 16)]
        delta = [u + [-sum(u)], [-z for z in u] + [sum(u)]]
        g = [[dx/v for dx, v in zip(row, pr)] for row, pr in zip(delta, p)]
        sim = [row[:] for row in p]
        for z in range(2):
            w = 4*u[z]/(b*c)
            assert abs(w) <= 1 and abs(c*t) < 1
            for x, y in product(range(2), (z, 2)):
                sim[x][y] -= b/4
                assert sim[x][y] >= 0
                for a in (-1, 1):
                    h = (1 if y == z else -1)
                    sim[x][y] += b*(1+t*c*a*h)/4 * ((1+w*a*(-1)**x)/2)
                checks += 1
        assert all(sim[x][y] == p[x][y]*(1+t*g[x][y])
                   for x, y in product(range(2), range(3)))
        assert all(sum(row) == 0 for row in delta)
        assert all(sum(col) == 0 for col in zip(*delta))
        tables[j, i] = sim, g
    # Select from the whole observed word, then multiply conditional factors.
    mass = F(0)
    for ys in product(range(3), repeat=4):
        j = sum(ys) % 3
        local = F(0)
        base = F(1)
        for y in ys:
            base *= sum(row[y] for row in p)
        for xs in product(range(2), repeat=4):
            via_sim = via_tilt = F(1)
            for i, (x, y) in enumerate(zip(xs, ys)):
                sim, g = tables[j, i]
                via_sim *= sim[x][y]
                via_tilt *= p[x][y]*(1+t*g[x][y])
            assert via_sim == via_tilt
            local += via_sim
        assert local == base
        mass += local
    assert mass == 1
    return checks, 6**4


def advice():
    # X fair, E[Y|X]=X/2, g=XY-1/2, h=Y, f(X)=3X/4.
    for x in (-1, 1):
        assert sum((1+F(x*y, 2))/2*y*(x*y-F(1, 2)) for y in (-1, 1)) == F(3*x, 4)
    # n=m^2*length. E |sum f| / sqrt(length) is the total normalized drift.
    answers = []
    for length in (1, 4, 16, 64, 256, 1024):
        e = F(3*sum(abs(2*i-length)*comb(length, i) for i in range(length+1)),
              4*2**length)
        answers.append(float(e)/sqrt(length))
    assert abs(answers[-1] - 0.75*sqrt(2/pi)) < 0.0002
    return answers


if __name__ == "__main__":
    print("rectangle entries and selected words", rectangle_table())
    print("normalized advice drifts", advice())
