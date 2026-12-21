"""Independent finite controls for the detector alphabet proof. Python 3.13."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import asin, comb, fsum, log, sin, sqrt


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def check_counts():
    checks = 0
    for n in range(1, 9):
        for ps in combinations_with_replacement([F(0), F(1, 9), F(1, 2), F(3, 4)], n):
            law = [F(1)]
            for p in ps:
                law = multiply(law, [1-p, p])
            moments = [sum(comb(k, j)*c for k, c in enumerate(law))/n**j
                       for j in range(13)]
            powers = [F(0)]
            for j in range(1, 13):
                residual = j*moments[j] - sum((-1)**(i-1)*moments[j-i]*powers[i]
                                               for i in range(1, j))
                powers.append((-1)**(j-1)*residual)
                assert powers[j]*n**j == sum(p**j for p in ps)
                checks += 1
    return checks


def check_filters():
    checks = 0
    for bits in [6, 16, 64, 120]:
        for k in range(1, 13):
            nodes = [F(1, 2)+F(j, 2**bits) for j in range(k)] + [F(3, 4)]
            q = [F(1)]
            for x in nodes:
                q = multiply(q, [1, -1/x])
            q[0] -= 1
            f = multiply(q, q)
            assert f[:2] == [0, 0]
            assert sum(map(abs, f)) <= (1+3**len(nodes))**2
            # Signed masses of opposite signs at adjacent nodes.
            ww = [(-1)**j*F(j+1, k+1) for j in range(k+1)]
            assert sum(c*sum(w*x**j for w, x in zip(ww, nodes))
                       for j, c in enumerate(f)) == sum(ww)
            checks += 1
    return checks


def check_transform():
    # Floating point only. Independently integrate the two full kernels,
    # compare with actual integer times on equal active lists plus padding.
    checks = 0
    for j in [2, 3, 4, 8, 12]:
        dx = 1/1024
        grid = [(i+.5)*dx for i in range(128*1024)]
        f = [dx * sin(x)**(2*j) / x**3 for x in grid]
        c = fsum(f)
        b = fsum(y*log(x) for x, y in zip(grid, f))
        if j == 2:
            assert abs(c - log(2)) < 4e-5
        for m in [20, 26, 32]:
            n = 2**m
            for count in [2**(m//2), 2**(3*m//4), n]:
                theta = asin(1/sqrt(count))
                val = count * fsum(log(n/t**2)*sin(t*theta)**(2*j)/t**3
                                   for t in range(1, int(sqrt(n))+1))
                assert abs(val-c*log(n/count)) < 3
                if count < n:
                    assert abs(val-c*log(n/count)+2*b) < .05
                checks += 1
    return checks


if __name__ == "__main__":
    print("exact normalized powers", check_counts())
    print("exact filters", check_filters())
    print("numerical transform checks", check_transform())
