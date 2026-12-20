"""Rational controls for the three-record inequality and price comparison."""
from fractions import Fraction as F
from itertools import product, combinations


def triangles():
    # 0 absent, 1 good, 2 good with left listed, 3 good with right listed.
    count = tight = 0
    for pattern in product(range(4), repeat=3):
        degree, marks = [0]*3, [0]*3
        for key, (i, j) in zip(pattern, combinations(range(3), 2)):
            if key:
                degree[i] += 1
                degree[j] += 1
            if key >= 2:
                marks[(i, j)[key-2]] += 1
        edges = sum(degree)//2
        wedges, double = degree.count(2), marks.count(2)
        assert wedges == edges*(edges-1)//2 and double <= int(edges >= 2)
        assert 3*(wedges+double) <= 4*edges
        tight += int(edges > 0 and 3*(wedges+double) == 4*edges)
        count += 1
    assert tight == 9  # 3 choices of center, 3 markings of opposite edge
    return count


def tournament(weights):
    # Always good. Higher record marked, a fresh fair coin breaks a tie.
    p = [F(w, sum(weights)) for w in weights]
    b = [sum(p[:i])+a/2 for i, a in enumerate(p)]
    second = sum(a*x*x for a, x in zip(p, b))
    assert second == F(1, 3)-sum(a**3 for a in p)/12
    assert 3*(1+second) <= 4
    return second


def overlapping_sets():
    # A hostile independent proposal with completely correlated names.
    # Compare to independent uniform names for the same tag.
    n, m, k = 5, 4, 3
    sets = [list(combinations(range(n), j)) for j in (m, k)]
    for cell in (F(1, 4), F(1, 2), F(1)):
        for cap in (F(1, 5), F(2, 3), F(3, 2)):
            want = F(m*k, n*n)*min(cell, cap)
            result = []
            for equal in (False, True):
                overlap = []
                for left, right in product(*sets):
                    overlap.append(sum(min(cap/(n*n),
                                           cell*int(i == j)/n if equal else cell/(n*n))
                                       for i, j in product(left, right)))
                result.append(sum(overlap)/len(overlap))
            assert result[0] == want and result[1] <= want


def tiny_prices():
    # Numerical constants are checked as rationals, including margins
    # that disappear in double precision. Size parameters test arithmetic.
    tau = F(1, 1000)
    for q in [10**12+1, 10**16+1, 2**500]:
        delta = F(1, 2*q)
        w = delta/1000
        gamma, d = w/1000, w/10**5
        assert (1-F(707, 1000))*(w+2*d) < F(294, 1000)*w
        assert (1-F(65, 100)*w)*(1+2*gamma) < (1-F(32, 100)*w)**2*(1-gamma)
        for k in [1, 17, 2**150]:
            dim = 2
            while k*delta/(q**(dim//2)*tau**2) > F(1, 20000):
                dim += 2
            degree = q**dim
            n = 2*q*degree
            assert delta/tau**2+k*F(q**(dim//2), n)/tau**2 <= F(1, 10000)
            for weight in [F(1), F(1, 2**5000), F(1, n**2)]:
                ell = min(F(1), w/(weight*n*tau))
                assert weight*ell/tau <= w/(n*tau**2)


if __name__ == "__main__":
    print("three-record patterns", triangles())
    for n in (2, 5, 25, 100):
        assert tournament([1]*n) == F(1, 3)-F(1, 12*n*n)
        tournament([2**i for i in range(n)])
    overlapping_sets()
    tiny_prices()
    print("8 tournaments, 9 name couplings, 27 branch/graph bounds passed")
